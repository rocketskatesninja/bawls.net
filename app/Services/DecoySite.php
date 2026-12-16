<?php

namespace App\Services;

use Illuminate\Http\UploadedFile;
use Illuminate\Support\Facades\File;
use Illuminate\Support\Facades\Log;
use Illuminate\Support\Facades\Process;
use Illuminate\Support\Str;

/**
 * The decoy's site: which theme it serves, and the made-up company it says it is.
 *
 * The choice is saved to storage/app/decoy/site.json, in the one folder of the
 * app the sandboxed decoy can read (like BrowserCheck's flag). The decoy
 * follows the file within seconds, without a restart. Until the console saves
 * one, it serves what bawls.conf chose (config bawls.decoy).
 *
 * Uploaded sites live beside the file in themes/<slug>. sensors/site_upload.py
 * unpacks them under the decoy's own rules.
 */
class DecoySite
{
    public const UPLOAD_PREFIX = 'upload:';

    /** The decoy's rules for a site name (SITE_NAME_RE in sensors/decoy_sensor.py). */
    public const NAME_PATTERN = "/^[A-Za-z0-9][A-Za-z0-9 &.,'-]{1,59}$/D";

    /** The decoy's rules for a domain (DOMAIN_RE). */
    public const DOMAIN_PATTERN = '/^(?=.{4,253}$)([a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}$/D';

    /** An uploaded site's folder (THEME_NAME_RE). */
    public const SLUG_PATTERN = '[a-z0-9][a-z0-9_-]{0,39}';

    /** The largest zip taken, in kilobytes. The FPM pool's upload limit is set to match. */
    public const MAX_UPLOAD_KB = 20 * 1024;

    /** Uploaded sites kept at once: each may be 100 MB unpacked. */
    public const MAX_UPLOADS = 10;

    /** The decoy's own default theme, when bawls.conf names none. */
    private const DEFAULT_THEME = 'bawls-inc';

    public function folder(): string
    {
        return storage_path('app/decoy');
    }

    public function uploadsFolder(): string
    {
        return $this->folder().'/themes';
    }

    private function siteFile(): string
    {
        return $this->folder().'/site.json';
    }

    /**
     * What the console saved; empty where nothing is (or what is breaks the
     * decoy's rules, which it ignores too).
     *
     * @return array{theme: string, name: string, domain: string}
     */
    public function saved(): array
    {
        $data = $this->json($this->siteFile());

        return [
            'theme' => $this->text($data, 'theme'),
            'name' => $this->text($data, 'name', self::NAME_PATTERN),
            'domain' => $this->text($data, 'domain', self::DOMAIN_PATTERN),
        ];
    }

    /**
     * A JSON file's object; empty if there is no such file or it holds none.
     *
     * @return array<string, mixed>
     */
    private function json(string $file): array
    {
        $data = is_file($file) ? json_decode((string) file_get_contents($file), true) : null;

        return is_array($data) ? $data : [];
    }

    /**
     * A text field of that object; empty if it isn't text or breaks the pattern.
     *
     * @param  array<string, mixed>  $data
     */
    private function text(array $data, string $key, ?string $pattern = null): string
    {
        $value = $data[$key] ?? null;

        return is_string($value) && ($pattern === null || preg_match($pattern, $value)) ? $value : '';
    }

    /**
     * What the decoy serves: the console's choice, else bawls.conf's, falling
     * back field by field the way the decoy does.
     *
     * @return array{theme: string, name: string, domain: string}
     */
    public function serving(): array
    {
        $saved = $this->saved();

        return [
            'theme' => $saved['theme'] !== '' ? $saved['theme'] : $this->installerTheme(),
            'name' => $saved['name'] !== '' ? $saved['name'] : $this->installerName(),
            'domain' => $saved['domain'],
        ];
    }

    /**
     * bawls.conf's THEME as a theme id: a built-in theme's name, or '' when it
     * is a folder of the owner's own (which the decoy serves for theme '').
     */
    public function installerTheme(): string
    {
        $folder = $this->installerFolder();

        if ($folder === '') {
            return self::DEFAULT_THEME;
        }

        return ! str_contains($folder, '/') || dirname($folder) === base_path('sensors/themes') ? basename($folder) : '';
    }

    /** The folder bawls.conf's THEME names, as the installer passed it on. */
    private function installerFolder(): string
    {
        return rtrim((string) config('bawls.decoy.theme'), '/');
    }

    /** bawls.conf's SITE_NAME, if it follows the decoy's rules. */
    public function installerName(): string
    {
        $name = trim((string) config('bawls.decoy.site_name'));

        return preg_match(self::NAME_PATTERN, $name) ? $name : '';
    }

    /**
     * Every site the decoy can serve: the built-in themes (those that need no
     * name first, the companies, then the one company that is always itself),
     * the owner's uploads, and bawls.conf's own folder when THEME names one.
     *
     * @return list<array{id: string, name: string, description: string, kind: string, needs_name: bool, fixed_name: string, thumbnail: ?string}>
     */
    public function themes(): array
    {
        $builtIn = [];
        foreach (glob(base_path('sensors/themes/*/theme.json')) ?: [] as $file) {
            $id = basename(dirname($file));
            $theme = $this->describe($id, $file, 'built-in');
            if ($theme !== null) {
                $theme['thumbnail'] = is_file(public_path("images/themes/{$id}.jpg")) ? "/images/themes/{$id}.jpg" : null;
                $builtIn[] = $theme;
            }
        }
        usort($builtIn, fn (array $a, array $b): int => [$a['fixed_name'] !== '', $a['needs_name'], $a['name']]
            <=> [$b['fixed_name'] !== '', $b['needs_name'], $b['name']]);

        $uploads = [];
        foreach ($this->uploads() as $slug) {
            $theme = $this->describe(self::UPLOAD_PREFIX.$slug, "{$this->uploadsFolder()}/{$slug}/theme.json", 'upload');
            if ($theme !== null) {
                $uploads[] = $theme;
            }
        }

        $own = $this->installerTheme() === ''
            ? $this->describe('', $this->installerFolder().'/theme.json', 'bawls.conf')
            : null;

        return [...$builtIn, ...$uploads, ...($own !== null ? [$own] : [])];
    }

    /**
     * The uploaded sites' folder names, oldest first.
     *
     * @return list<string>
     */
    public function uploads(): array
    {
        $folders = array_filter(
            glob($this->uploadsFolder().'/*', GLOB_ONLYDIR) ?: [],
            fn (string $folder): bool => ! is_link($folder) && preg_match('/^'.self::SLUG_PATTERN.'$/D', basename($folder)) === 1,
        );
        usort($folders, fn (string $a, string $b): int => filemtime($a) <=> filemtime($b));

        return array_values(array_map('basename', $folders));
    }

    /**
     * One site for the list, from its theme.json; null if that can't be read.
     * A built-in theme describes itself; the owner's own are described here.
     *
     * @return array{id: string, name: string, description: string, kind: string, needs_name: bool, fixed_name: string, thumbnail: ?string}|null
     */
    private function describe(string $id, string $file, string $kind): ?array
    {
        $data = $this->json($file);
        if (! is_array($data['pages'] ?? null)) {
            return null;
        }
        $pages = count(array_unique(array_filter($data['pages'], 'is_string')));

        return [
            'id' => $id,
            'name' => $this->text($data, 'name') ?: basename(dirname($file)),
            'description' => match ($kind) {
                'upload' => "Uploaded · {$pages} ".Str::plural('page', $pages),
                'bawls.conf' => 'THEME in bawls.conf: '.dirname($file),
                default => $this->text($data, 'description'),
            },
            'kind' => $kind,
            'needs_name' => ($data['named'] ?? false) === true && $this->text($data, 'fixed_name') === '',
            'fixed_name' => $this->text($data, 'fixed_name'),
            'thumbnail' => null,
        ];
    }

    /**
     * Save the owner's choice for the decoy to pick up. The file is only
     * rewritten when something changed, so the decoy only reloads then.
     */
    public function save(string $theme, string $name, string $domain): void
    {
        $site = ['theme' => $theme, 'name' => $name, 'domain' => $domain];
        if (is_file($this->siteFile()) && $this->saved() === $site) {
            return;
        }

        File::ensureDirectoryExists($this->folder(), 0775);
        $temp = $this->siteFile().'.'.bin2hex(random_bytes(4));
        file_put_contents($temp, json_encode($site, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES | JSON_THROW_ON_ERROR)."\n");
        // World-readable: the decoy runs as a user of its own.
        chmod($temp, 0644);
        rename($temp, $this->siteFile());
    }

    /**
     * Unpack an uploaded zip into a new site the decoy can serve.
     *
     * @return array{id: string, name: string, pages: int, sign_ins: int, files: int, theme_json: string, named: bool, warnings: list<string>}
     *
     * @throws DecoySiteError why the zip can't be used
     */
    public function upload(UploadedFile $zip): array
    {
        $label = $this->label($zip->getClientOriginalName());
        File::ensureDirectoryExists($this->uploadsFolder(), 0755);
        chmod($this->uploadsFolder(), 0755);
        // Hidden until it has passed: the list and the decoy never see it half-made.
        $incoming = $this->uploadsFolder().'/.incoming-'.bin2hex(random_bytes(6));

        $result = Process::timeout(120)->run([
            config('bawls.decoy.python'), '-I', base_path('sensors/site_upload.py'),
            $zip->getRealPath(), $incoming, $label,
        ]);
        $summary = json_decode($result->output(), true);
        if (! $result->successful() || ! is_array($summary)) {
            File::deleteDirectory($incoming);
            if ($result->exitCode() === 1 && trim($result->errorOutput()) !== '') {
                throw new DecoySiteError(trim($result->errorOutput()));
            }
            Log::error('site_upload.py failed', ['exit' => $result->exitCode(), 'stderr' => $result->errorOutput()]);
            throw new DecoySiteError('The site couldn\'t be unpacked: the unpacker failed (see the console\'s log).');
        }

        $slug = $this->freeSlug($label);
        rename($incoming, "{$this->uploadsFolder()}/{$slug}");

        return ['id' => self::UPLOAD_PREFIX.$slug, ...$summary];
    }

    /** Delete an uploaded site. The caller makes sure the decoy isn't serving it. */
    public function delete(string $slug): bool
    {
        $folder = "{$this->uploadsFolder()}/{$slug}";
        if (! in_array($slug, $this->uploads(), true)) {
            return false;
        }

        // Removes links found inside rather than following them.
        return File::deleteDirectory($folder);
    }

    /** What the site is called in the list: the zip's own name, tidied. */
    private function label(string $filename): string
    {
        $label = preg_replace('/[^\pL\pN &.,\'()_-]+/u', ' ', pathinfo($filename, PATHINFO_FILENAME)) ?? '';
        $label = Str::limit(trim((string) preg_replace('/\s+/', ' ', $label)), 60, '');

        return $label !== '' ? $label : 'Uploaded site';
    }

    private function freeSlug(string $label): string
    {
        $base = trim(Str::limit(Str::slug($label), 32, ''), '-');
        $base = preg_match('/^'.self::SLUG_PATTERN.'$/D', $base) ? $base : 'site';
        $slug = $base;
        for ($n = 2; file_exists("{$this->uploadsFolder()}/{$slug}"); $n++) {
            $slug = "{$base}-{$n}";
        }

        return $slug;
    }
}
