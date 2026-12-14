<?php

namespace App\Http\Controllers;

use App\Services\DecoySite;
use App\Services\DecoySiteError;
use Illuminate\Http\RedirectResponse;
use Illuminate\Http\Request;
use Illuminate\Validation\ValidationException;
use Inertia\Inertia;

/**
 * The owner's own decoy sites: upload a zip, delete one. Which site the decoy
 * serves is saved with the rest of the Settings page.
 */
class DecoySiteController extends Controller
{
    public function store(Request $request, DecoySite $site): RedirectResponse
    {
        $mb = intdiv(DecoySite::MAX_UPLOAD_KB, 1024);
        $request->validate([
            'site' => ['required', 'file', 'extensions:zip', 'max:'.DecoySite::MAX_UPLOAD_KB],
        ], [
            'site.required' => 'Choose a .zip file to upload.',
            'site.uploaded' => "The upload didn't arrive whole. Zips up to {$mb} MB are taken.",
            'site.extensions' => 'Upload the site as a .zip file.',
            'site.max' => "The zip is over {$mb} MB; bawls takes sites up to {$mb} MB zipped.",
        ]);

        if (count($site->uploads()) >= DecoySite::MAX_UPLOADS) {
            throw ValidationException::withMessages([
                'site' => 'There are already '.DecoySite::MAX_UPLOADS.' uploaded sites. Delete one first.',
            ]);
        }

        try {
            $summary = $site->upload($request->file('site'));
        } catch (DecoySiteError $error) {
            throw ValidationException::withMessages(['site' => $error->getMessage()]);
        }

        Inertia::flash('decoy_upload', $summary);

        return back();
    }

    public function destroy(string $slug, DecoySite $site): RedirectResponse
    {
        if ($site->serving()['theme'] === DecoySite::UPLOAD_PREFIX.$slug) {
            throw ValidationException::withMessages([
                'site' => 'The decoy is serving that site. Save another one first, then delete it.',
            ]);
        }
        abort_unless($site->delete($slug), 404);

        return back();
    }
}
