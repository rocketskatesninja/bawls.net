<script setup>
import FilterButton from '../FilterButton.vue';
import { quote } from '../../stream';

// Activity per site: the decoy and each real site bawls watches (App\Services\OverviewWindow::sites).
// A site with nothing in the last week still has its row, so quiet doesn't look like missing.
defineProps({ sites: { type: Array, required: true } }); // [{ site, day, week, last_seen }]
const emit = defineEmits(['filter']);
const filter = (condition, exclude) => emit('filter', condition, exclude);
</script>

<template>
    <div class="border border-grid bg-panel">
        <div class="border-b border-grid px-4 py-2">
            <h2 class="text-[0.8125rem] uppercase tracking-[0.2em] text-ink-dim">Sites</h2>
        </div>
        <table class="w-full text-[0.8125rem]">
            <thead class="text-left text-ink-faint">
                <tr>
                    <th class="px-4 py-1.5 font-normal">Site</th>
                    <th class="px-2 py-1.5 text-right font-normal" title="Events in the last 24 hours">24h</th>
                    <th class="px-4 py-1.5 text-right font-normal" title="Events in the last 7 days">7d</th>
                </tr>
            </thead>
            <tbody>
                <tr v-for="row in sites" :key="row.site" class="border-t border-grid/60 align-top">
                    <td class="w-full max-w-0 px-4 py-1">
                        <FilterButton
                            class="block max-w-full truncate text-left hover:text-phosphor hover:underline"
                            :class="row.week ? 'text-ink' : 'text-ink-dim'"
                            :condition="`site == ${quote(row.site)}`"
                            @filter="filter"
                        >{{ row.site }}</FilterButton>
                        <div class="truncate text-[0.75rem] text-ink-faint">
                            {{ row.last_seen ? `last seen ${row.last_seen}` : 'nothing in 7 days' }}
                        </div>
                    </td>
                    <td class="px-2 py-1 text-right tabular-nums" :class="row.day ? 'text-phosphor' : 'text-ink-faint'">{{ row.day.toLocaleString() }}</td>
                    <td class="px-4 py-1 text-right tabular-nums text-ink-dim">{{ row.week.toLocaleString() }}</td>
                </tr>
            </tbody>
        </table>
        <p class="text-balance border-t border-grid px-4 py-2 text-[0.75rem] text-ink-faint">
            Your real sites report exploit attempts only, so a quiet row is good news; the decoy counts every request. Click a site to see its events in the stream.
        </p>
    </div>
</template>
