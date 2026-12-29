<?php

namespace Tests\Feature;

use App\Models\Setting;
use App\Services\DecoySite;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Http\UploadedFile;
use Illuminate\Support\Collection;
use Illuminate\Support\Facades\File;
use Illuminate\Support\Facades\Process;
use Inertia\Testing\AssertableInertia as Assert;
use Tests\TestCase;

class DecoySiteTest extends TestCase
{
    use RefreshDatabase;

    private string $storage;

    private const LOOK = ['timezone' => 'UTC', 'accent' => '#39ff8b', 'text_size' => '100'];

    /** The built-in themes in the order the console lists them. */
    private const BUILT_IN = [
        'network-gateway', 'web-server',
        'accounting', 'dental-clinic', 'it-services', 'law-firm', 'property-management', 'software-company', 'web-hosting',
        'bawls-inc',
    ];

    protected function setUp(): void
    {
        parent::setUp();
        // A storage folder of its own: storage/app/decoy belongs to whoever
        // runs this console, and its decoy follows site.json live.
        $this->storage = sys_get_temp_dir().'/bawls-test-'.bin2hex(random_bytes(6));
        $this->app->useStoragePath($this->storage);
        config(['bawls.decoy.theme' => base_path('sensors/themes/web-server'), 'bawls.decoy.site_name' => '']);
    }

    protected function tearDown(): void
    {
        File::deleteDirectory($this->storage);
        parent::tearDown();
    }

    private function siteFile(): string
    {
        return $this->storage.'/app/decoy/site.json';
    }

    /** @return array<string, mixed>|null */
    private function savedSite(): ?array
    {
        return is_file($this->siteFile()) ? json_decode((string) file_get_contents($this->siteFile()), true) : null;
    }

    /**
     * A zip of these files (name => contents), as the browser would send it.
     *
     * @param  array<string, string>  $files
     */
    private function zip(array $files, string $name = 'Acme Site.zip'): UploadedFile
    {
        File::ensureDirectoryExists($this->storage);
        $path = $this->storage.'/'.bin2hex(random_bytes(4)).'.zip';
        Process::input(json_encode($files))->run([
            'python3', '-I', '-c',
            'import json, sys, zipfile'."\n".
            'with zipfile.ZipFile(sys.argv[1], "w") as z:'."\n".
            '    for n, c in json.load(sys.stdin).items(): z.writestr(n, c)',
            $path,
        ])->throw();

        return new UploadedFile($path, $name, 'application/zip', null, true);
    }

    public function test_none_of_it_is_reachable_signed_out(): void
    {
        $this->post('/settings/decoy-sites', ['site' => $this->zip(['index.html' => 'x'])])->assertNotFound();
        $this->delete('/settings/decoy-sites/acme-site')->assertNotFound();
        $this->assertSame([], app(DecoySite::class)->uploads());
    }

    public function test_the_page_shows_every_site_and_what_the_decoy_serves(): void
    {
        config(['bawls.decoy.site_name' => 'Harbor Lane Tools']);

        $this->signIn()->get('/settings')->assertOk()->assertInertia(fn (Assert $page) => $page
            ->where('decoy.values', ['site_theme' => 'web-server', 'site_name' => 'Harbor Lane Tools', 'site_domain' => ''])
            ->where('decoy.installerName', 'Harbor Lane Tools')
            // The plain pages first, the companies, then the one that is always itself.
            ->where('decoy.themes', fn (Collection $themes): bool => $themes->pluck('id')->all() === self::BUILT_IN)
            ->where('decoy.themes', fn (Collection $themes): bool => $themes->every(
                fn (array $theme): bool => $theme['thumbnail'] === "/images/themes/{$theme['id']}.jpg"))
            ->where('decoy.themes.1.needs_name', false)
            ->where('decoy.themes.2.needs_name', true)
            ->where('decoy.themes.9.fixed_name', 'Bawls Inc.')
            ->where('decoy.themes.9.needs_name', false)
        );
    }

    public function test_an_install_from_before_themes_shows_bawls_inc_serving(): void
    {
        config(['bawls.decoy.theme' => '']);

        $this->signIn()->get('/settings')->assertInertia(fn (Assert $page) => $page->where('decoy.values.site_theme', 'bawls-inc'));
    }

    public function test_saving_writes_the_site_for_the_decoy(): void
    {
        $this->signIn()->from('/settings')->put('/settings', [
            ...self::LOOK,
            'site_theme' => 'software-company',
            'site_name' => "Smith & O'Neil Equipment",
            'site_domain' => ' Example.COM ',
        ])->assertRedirect('/settings')->assertSessionHasNoErrors();

        $this->assertSame(
            ['theme' => 'software-company', 'name' => "Smith & O'Neil Equipment", 'domain' => 'example.com'],
            $this->savedSite(),
        );
        // The decoy runs as a user of its own.
        $this->assertSame('644', substr(sprintf('%o', fileperms($this->siteFile())), -3));
    }

    public function test_saving_the_same_site_again_leaves_the_file_alone(): void
    {
        $site = ['site_theme' => 'web-server', 'site_name' => null, 'site_domain' => null];
        $this->signIn()->put('/settings', [...self::LOOK, ...$site]);
        $inode = fileinode($this->siteFile());

        $this->put('/settings', [...self::LOOK, 'accent' => '#8fe3ff', ...$site])->assertSessionHasNoErrors();

        $this->assertSame($inode, fileinode($this->siteFile()));
    }

    public function test_a_site_that_puts_its_name_on_its_pages_needs_one(): void
    {
        $this->signIn()->from('/settings')->put('/settings', [
            ...self::LOOK, 'accent' => '#8fe3ff', 'site_theme' => 'software-company', 'site_name' => '',
        ])->assertSessionHasErrors(['site_name' => 'This site puts its name on every page: give it one.']);

        $this->assertNull($this->savedSite());
        $this->assertSame(0, Setting::count());

        // bawls.conf's SITE_NAME is the decoy's fallback, so it does.
        config(['bawls.decoy.site_name' => 'Harbor Lane Tools']);
        $this->put('/settings', [...self::LOOK, 'site_theme' => 'software-company', 'site_name' => ''])
            ->assertSessionHasNoErrors();
        $this->assertSame('', $this->savedSite()['name']);
    }

    public function test_only_names_domains_and_sites_the_decoy_takes_are_saved(): void
    {
        $this->signIn()->from('/settings')->put('/settings', [
            ...self::LOOK,
            'site_theme' => '../../etc',
            'site_name' => '<script>alert(1)</script>',
            'site_domain' => 'https://example.com/',
        ])->assertSessionHasErrors(['site_theme', 'site_name', 'site_domain']);
        $this->put('/settings', [...self::LOOK, 'site_theme' => ['software-company']])->assertSessionHasErrors(['site_theme']);

        $this->assertNull($this->savedSite());
    }

    public function test_the_console_look_saves_without_touching_the_site(): void
    {
        $this->signIn()->put('/settings', self::LOOK)->assertSessionHasNoErrors();

        $this->assertNull($this->savedSite());
    }

    public function test_an_uploaded_site_joins_the_list_with_what_was_found_in_it(): void
    {
        $this->signIn()->from('/settings')->followingRedirects()->post('/settings/decoy-sites', [
            'site' => $this->zip([
                'acme/index.html' => '<h1>Acme</h1>',
                'acme/signin.html' => '<form method="post" action="/session"><input type="password" name="pw"></form>',
                'acme/notes.php' => '<?php',
            ]),
        ])->assertOk()->assertInertia(fn (Assert $page) => $page
            ->hasFlash('decoy_upload.id', 'upload:acme-site')
            ->hasFlash('decoy_upload.name', 'Acme Site')
            ->hasFlash('decoy_upload.sign_ins', 1)
            ->where('decoy.themes.'.count(self::BUILT_IN).'.id', 'upload:acme-site')
            ->where('decoy.themes.'.count(self::BUILT_IN).'.kind', 'upload')
            ->where('decoy.themes.'.count(self::BUILT_IN).'.description', 'Uploaded · 2 pages')
        );

        $folder = $this->storage.'/app/decoy/themes/acme-site';
        $this->assertFileExists("{$folder}/theme.json");
        $this->assertFileDoesNotExist("{$folder}/notes.php");
        $this->assertSame('755', substr(sprintf('%o', fileperms($folder)), -3));

        // The same zip again is a second site, not a replacement.
        $this->post('/settings/decoy-sites', ['site' => $this->zip(['index.html' => 'x'])]);
        $this->assertSame(['acme-site', 'acme-site-2'], app(DecoySite::class)->uploads());

        // Saved, the decoy serves it.
        $this->put('/settings', [...self::LOOK, 'site_theme' => 'upload:acme-site'])->assertSessionHasNoErrors();
        $this->assertSame('upload:acme-site', $this->savedSite()['theme']);
    }

    public function test_a_zip_the_decoy_cant_serve_is_refused_with_the_reason(): void
    {
        $this->signIn()->from('/settings')
            ->post('/settings/decoy-sites', ['site' => $this->zip(['index.html' => 'x', '../../etc/cron.d/x.html' => 'x'])])
            ->assertSessionHasErrors(['site' => '../../etc/cron.d/x.html points outside the site; the zip may only hold the site\'s own files.']);

        $this->post('/settings/decoy-sites', ['site' => $this->zip(['about.html' => 'x'])])
            ->assertSessionHasErrors(['site' => 'There\'s no index.html at the top of the zip (or of its one folder); the decoy needs a home page.']);

        $this->post('/settings/decoy-sites', ['site' => UploadedFile::fake()->create('site.tar.gz', 10)])
            ->assertSessionHasErrors(['site' => 'Upload the site as a .zip file.']);

        $this->assertSame([], app(DecoySite::class)->uploads());
        $this->assertSame([], glob($this->storage.'/app/decoy/themes/.incoming-*') ?: []);
    }

    public function test_uploads_stop_at_the_limit(): void
    {
        foreach (range(1, DecoySite::MAX_UPLOADS) as $n) {
            File::ensureDirectoryExists($this->storage."/app/decoy/themes/site-{$n}");
        }

        $this->signIn()->from('/settings')
            ->post('/settings/decoy-sites', ['site' => $this->zip(['index.html' => 'x'])])
            ->assertSessionHasErrors(['site' => 'There are already 10 uploaded sites. Delete one first.']);
    }

    public function test_an_uploaded_site_can_be_deleted_unless_the_decoy_serves_it(): void
    {
        $this->signIn()->post('/settings/decoy-sites', ['site' => $this->zip(['index.html' => 'x'])]);
        $this->put('/settings', [...self::LOOK, 'site_theme' => 'upload:acme-site']);

        $this->from('/settings')->delete('/settings/decoy-sites/acme-site')
            ->assertSessionHasErrors(['site' => 'The decoy is serving that site. Save another one first, then delete it.']);
        $this->assertSame(['acme-site'], app(DecoySite::class)->uploads());

        $this->put('/settings', [...self::LOOK, 'site_theme' => 'web-server']);
        $this->from('/settings')->delete('/settings/decoy-sites/acme-site')->assertRedirect('/settings');
        $this->assertSame([], app(DecoySite::class)->uploads());

        $this->delete('/settings/decoy-sites/acme-site')->assertNotFound();
        $this->delete('/settings/decoy-sites/..')->assertNotFound();
    }

    public function test_a_theme_folder_of_bawls_confs_own_is_offered_as_itself(): void
    {
        $own = $this->storage.'/own-theme';
        File::ensureDirectoryExists($own);
        file_put_contents("{$own}/theme.json", json_encode(['name' => 'Our site', 'pages' => ['/' => 'index.html']]));
        config(['bawls.decoy.theme' => $own]);

        $this->signIn()->get('/settings')->assertInertia(fn (Assert $page) => $page
            ->where('decoy.values.site_theme', '')
            ->where('decoy.themes.'.count(self::BUILT_IN), fn ($theme) => $theme['id'] === '' && $theme['kind'] === 'bawls.conf'
                && $theme['name'] === 'Our site' && $theme['description'] === "THEME in bawls.conf: {$own}")
        );
    }
}
