<?php

namespace App\Http\Controllers;

use App\Services\DecoySite;
use App\Services\Settings;
use Closure;
use Illuminate\Http\RedirectResponse;
use Illuminate\Http\Request;
use Illuminate\Validation\Rule;
use Inertia\Inertia;
use Inertia\Response;

class SettingsController extends Controller
{
    public function edit(Settings $settings, DecoySite $site): Response
    {
        $serving = $site->serving();

        return Inertia::render('Settings', [
            'values' => $settings->all(),
            'defaults' => Settings::DEFAULTS,
            'zones' => Settings::zoneChoices(),
            'minContrast' => Settings::MIN_CONTRAST,
            'textSizes' => Settings::TEXT_SIZES,
            'decoy' => [
                'values' => [
                    'site_theme' => $serving['theme'],
                    'site_name' => $serving['name'],
                    'site_domain' => $serving['domain'],
                ],
                'themes' => $site->themes(),
                'installerName' => $site->installerName(),
                'maxUploadMb' => intdiv(DecoySite::MAX_UPLOAD_KB, 1024),
                'maxUploads' => DecoySite::MAX_UPLOADS,
            ],
        ]);
    }

    public function update(Request $request, Settings $settings, DecoySite $site): RedirectResponse
    {
        if (is_string($request->input('site_domain'))) {
            $request->merge(['site_domain' => strtolower($request->input('site_domain'))]);
        }
        $themes = collect($site->themes())->keyBy('id');
        // A site that shows its name needs one: the field's, or bawls.conf's.
        $picked = $request->input('site_theme') ?? '';
        $needsName = is_string($picked) && ($themes[$picked]['needs_name'] ?? false) && $site->installerName() === '';

        $values = $request->validate([
            'timezone' => ['required', 'string', 'timezone:all'],
            'accent' => ['required', 'string', 'regex:/^#[0-9a-fA-F]{6}$/', function (string $attribute, mixed $value, Closure $fail): void {
                if (preg_match('/^#[0-9a-fA-F]{6}$/', $value) && Settings::contrast($value) < Settings::MIN_CONTRAST) {
                    $fail('That colour is too dark to read on the console\'s black background.');
                }
            }],
            'text_size' => ['required', 'string', Rule::in(array_column(Settings::TEXT_SIZES, 'value'))],
            // The decoy site, when the page sends it.
            'site_theme' => ['nullable', 'string', Rule::in($themes->keys()->all())],
            'site_name' => [Rule::requiredIf($needsName), 'nullable', 'string', 'regex:'.DecoySite::NAME_PATTERN],
            'site_domain' => ['nullable', 'string', 'regex:'.DecoySite::DOMAIN_PATTERN],
        ], [
            'accent.regex' => 'Use a colour like #39ff8b.',
            'timezone.timezone' => 'Pick a time zone from the list.',
            'text_size.in' => 'Pick one of the text sizes.',
            'site_theme.in' => 'Pick one of the sites.',
            'site_name.required' => 'This site puts its name on every page: give it one.',
            'site_name.regex' => 'Use 2 to 60 letters, digits, spaces and & . , \' - (starting with a letter or digit).',
            'site_domain.regex' => 'Use a domain like example.com, without https:// or a path.',
        ]);

        $settings->update([
            'timezone' => $values['timezone'],
            'accent' => strtolower($values['accent']),
            'text_size' => $values['text_size'],
        ]);
        if ($request->has('site_theme')) {
            $site->save($values['site_theme'] ?? '', $values['site_name'] ?? '', $values['site_domain'] ?? '');
        }

        return back();
    }
}
