<script setup>
import { computed, ref } from 'vue';
import { router, useForm, usePage } from '@inertiajs/vue3';

// The Settings page's decoy section: name the site, pick one, upload your own.
// The choice is part of the page's one form (saved with its Save button);
// uploading and deleting act at once.
const props = defineProps({
    form: Object,          // the page's form: site_theme, site_name, site_domain
    decoy: Object,         // values (what's saved), themes, installerName, maxUploadMb, maxUploads
    nameGiven: Boolean,    // the site has a name, here or in bawls.conf
    missingName: Boolean,  // the picked site needs one and has none
});

const page = usePage();
const field = 'w-full border border-edge bg-void px-2 py-1 text-[0.8125rem] text-ink outline-none placeholder:text-ink-faint focus:border-phosphor/60';
const serving = computed(() => props.decoy.values.site_theme);
const uploadCount = computed(() => props.decoy.themes.filter((t) => t.kind === 'upload').length);

const upload = useForm({ site: null });
const fileInput = ref(null);
const uploaded = ref(null);   // what the last upload found
const tooBig = computed(() => (upload.site?.size > props.decoy.maxUploadMb * 1024 * 1024
    ? `That zip is over ${props.decoy.maxUploadMb} MB; bawls takes sites up to ${props.decoy.maxUploadMb} MB zipped.`
    : ''));
const siteError = computed(() => tooBig.value || upload.errors.site || page.props.errors?.site || '');

function chooseFile(event) {
    upload.clearErrors();
    upload.site = event.target.files[0] ?? null;
}

function sendUpload() {
    upload.post('/settings/decoy-sites', {
        forceFormData: true,
        preserveScroll: true,
        preserveState: true,
        onSuccess: (visit) => {
            uploaded.value = visit.flash?.decoy_upload ?? null;
            // Picked, ready to save; a site that needs a name waits for one.
            const site = props.decoy.themes.find((t) => t.id === uploaded.value?.id);
            if (site && (!site.needs_name || props.nameGiven)) props.form.site_theme = site.id;
            upload.reset();
            if (fileInput.value) fileInput.value.value = '';
        },
    });
}

function remove(theme) {
    if (!window.confirm(`Delete "${theme.name}" from this server?`)) return;
    router.delete(`/settings/decoy-sites/${theme.id.slice('upload:'.length)}`, {
        preserveScroll: true,
        preserveState: true,
        onSuccess: () => {
            if (props.form.site_theme === theme.id) props.form.site_theme = serving.value;
            if (uploaded.value?.id === theme.id) uploaded.value = null;
        },
    });
}
</script>

<template>
    <section class="border border-grid bg-panel lg:col-span-2">
        <h2 class="border-b border-grid px-4 py-2 text-[0.8125rem] uppercase tracking-[0.2em] text-ink-dim">Decoy site</h2>
        <div class="space-y-5 p-4">
            <p class="max-w-3xl text-[0.8125rem] text-ink-dim">
                What anyone but you finds at this server's address. The bait (a stray .env, a WordPress
                sign-in and the like) goes by the same name, so the two agree. Once saved, the decoy
                switches within a few seconds.
            </p>

            <div class="flex flex-wrap gap-x-8 gap-y-4">
                <div class="w-full max-w-80 space-y-1.5">
                    <label for="site-name" class="block text-[0.8125rem] text-ink-dim">Site name</label>
                    <input
                        id="site-name"
                        v-model="form.site_name"
                        type="text"
                        maxlength="60"
                        spellcheck="false"
                        :placeholder="decoy.installerName || 'A made-up company'"
                        :class="field"
                    />
                    <p v-if="form.errors.site_name" class="text-[0.8125rem] text-alarm">{{ form.errors.site_name }}</p>
                    <p v-else-if="missingName" class="text-[0.8125rem] text-alarm">This site puts its name on every page: give it one.</p>
                    <p v-else class="text-[0.75rem] text-ink-faint">
                        The company the site belongs to.<template v-if="decoy.installerName"> Empty: bawls.conf's, {{ decoy.installerName }}.</template>
                    </p>
                </div>
                <div class="w-full max-w-64 space-y-1.5">
                    <label for="site-domain" class="block text-[0.8125rem] text-ink-dim">Domain <span class="text-ink-faint">(optional)</span></label>
                    <input
                        id="site-domain"
                        v-model.trim="form.site_domain"
                        type="text"
                        maxlength="253"
                        spellcheck="false"
                        placeholder="example.com"
                        class="lowercase" :class="field"
                    />
                    <p v-if="form.errors.site_domain" class="text-[0.8125rem] text-alarm">{{ form.errors.site_domain }}</p>
                    <p v-else class="text-[0.75rem] text-ink-faint">What pages call the site when someone came by IP address.</p>
                </div>
            </div>

            <div class="grid gap-3 sm:grid-cols-2 xl:grid-cols-4" role="radiogroup" aria-label="Decoy site">
                <div
                    v-for="t in decoy.themes"
                    :key="t.id"
                    class="flex flex-col border"
                    :class="form.site_theme === t.id ? 'border-ink' : 'border-edge'"
                >
                    <button
                        type="button"
                        role="radio"
                        :aria-checked="form.site_theme === t.id"
                        :disabled="t.needs_name && !nameGiven && form.site_theme !== t.id"
                        :title="t.needs_name && !nameGiven ? 'Give the site a name first' : ''"
                        class="group flex flex-1 flex-col text-left disabled:cursor-not-allowed disabled:opacity-40"
                        @click="form.site_theme = t.id"
                    >
                        <img
                            v-if="t.thumbnail"
                            :src="t.thumbnail"
                            width="480"
                            height="300"
                            alt=""
                            class="block h-auto w-full border-b border-grid"
                        />
                        <span v-else class="flex aspect-[16/10] w-full items-center justify-center border-b border-grid bg-void px-4 text-center text-[0.75rem] uppercase tracking-[0.15em] text-ink-faint">
                            {{ t.kind === 'upload' ? 'Your upload' : 'Your own theme' }}
                        </span>
                        <span class="flex flex-1 flex-col gap-1 p-3">
                            <span class="flex items-baseline justify-between gap-2">
                                <span class="text-[0.8125rem] font-bold" :class="form.site_theme === t.id ? 'text-ink' : 'text-ink-dim group-hover:text-ink'">{{ t.name }}</span>
                                <span v-if="t.id === serving" class="shrink-0 text-[0.75rem] uppercase tracking-[0.15em] text-phosphor">
                                    <span class="mr-1 inline-block h-1.5 w-1.5 rounded-full bg-phosphor" />Serving
                                </span>
                            </span>
                            <span class="break-words text-[0.75rem] text-ink-faint">{{ t.description }}</span>
                        </span>
                    </button>
                    <div v-if="t.kind === 'upload'" class="flex justify-end border-t border-grid px-3 py-1.5">
                        <button
                            type="button"
                            class="text-[0.75rem] uppercase tracking-[0.15em] text-ink-faint hover:text-alarm disabled:cursor-not-allowed disabled:opacity-40 disabled:hover:text-ink-faint"
                            :disabled="t.id === serving"
                            :title="t.id === serving ? 'The decoy is serving it: save another site first' : ''"
                            @click="remove(t)"
                        >
                            Delete
                        </button>
                    </div>
                </div>
            </div>

            <!-- Upload your own -->
            <div class="space-y-3 border-t border-grid pt-4">
                <h3 class="text-[0.8125rem] text-ink">Upload your own</h3>
                <p class="max-w-3xl text-[0.8125rem] text-ink-dim">
                    A .zip of a plain site (pages, styles, scripts, images and fonts) up to {{ decoy.maxUploadMb }} MB,
                    with index.html at its top. Each page answers at its own address, and a form with a password
                    field becomes a sign-in the decoy records. Use a site you made or may use, never a copy of a
                    real organisation's.
                </p>
                <div class="flex flex-wrap items-center gap-3">
                    <input
                        ref="fileInput"
                        type="file"
                        accept=".zip,application/zip"
                        aria-label="The site, as a .zip"
                        class="w-full max-w-80 text-[0.8125rem] text-ink-dim file:mr-3 file:cursor-pointer file:border file:border-edge file:bg-void file:px-3 file:py-1 file:text-[0.8125rem] file:text-ink-dim hover:file:border-phosphor/50 hover:file:text-phosphor"
                        @change="chooseFile"
                    />
                    <button
                        type="button"
                        class="border border-edge px-3 py-1 text-[0.8125rem] uppercase tracking-[0.15em] text-ink-dim hover:border-phosphor/50 hover:text-phosphor disabled:cursor-not-allowed disabled:opacity-40 disabled:hover:border-edge disabled:hover:text-ink-dim"
                        :disabled="!upload.site || !!tooBig || upload.processing || uploadCount >= decoy.maxUploads"
                        @click="sendUpload"
                    >
                        {{ upload.processing ? 'Uploading' : 'Upload' }}
                    </button>
                    <span class="text-[0.75rem] tabular-nums text-ink-faint">{{ uploadCount }} of {{ decoy.maxUploads }} uploaded</span>
                </div>
                <p v-if="siteError" class="text-[0.8125rem] text-alarm">{{ siteError }}</p>

                <div v-if="uploaded" class="max-w-3xl border border-grid bg-void px-4 py-3 text-[0.8125rem]">
                    <p class="text-ink">
                        Uploaded "{{ uploaded.name }}": {{ uploaded.pages }} page{{ uploaded.pages === 1 ? '' : 's' }},
                        {{ uploaded.sign_ins }} sign-in form{{ uploaded.sign_ins === 1 ? '' : 's' }}.
                        <template v-if="form.site_theme === uploaded.id">It's picked above: save to serve it.</template>
                    </p>
                    <ul v-if="uploaded.warnings.length" class="mt-2 list-disc space-y-1 pl-5 text-ink-dim">
                        <li v-for="(warning, i) in uploaded.warnings" :key="i">{{ warning }}</li>
                    </ul>
                </div>
            </div>
        </div>
    </section>
</template>
