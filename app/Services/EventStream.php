<?php

namespace App\Services;

use App\Models\Alert;
use App\Models\Event;
use Illuminate\Database\Eloquent\Builder;
use Illuminate\Support\Collection;

/**
 * The event stream under its display filter (App\Services\DisplayFilter):
 * the one place that turns filter text into a query, shared by the overview's
 * paged list and the export, so both always show the same events.
 */
class EventStream
{
    /** Rows a page: 25, 50 or 100 as chosen in the console, within these limits. */
    public const PER_PAGE = 50;

    public const MIN_PER_PAGE = 5;

    public const MAX_PER_PAGE = 100;

    public function __construct(private Settings $settings) {}

    /**
     * Every event the filter matches, newest first.
     *
     * @return Builder<Event>
     *
     * @throws DisplayFilterError when the filter doesn't parse
     */
    public function query(string $filter): Builder
    {
        $query = Event::query();
        DisplayFilter::parse(trim($filter))?->apply($query, $this->settings->timezone());

        return $query->latest('occurred_at')->latest('id');
    }

    /**
     * One page of the stream; a page past the end shows the last one. A
     * filter that doesn't parse comes back as `error`, with no rows (the page
     * keeps showing its last good ones).
     *
     * @return array{filter: string, rows: list<array<string, mixed>>, matched: int, page: int, per: int, pages: int, error: array{message: string, at: int}|null}
     */
    public function page(string $filter, int $page, int $per): array
    {
        $filter = trim($filter);
        $per = max(self::MIN_PER_PAGE, min(self::MAX_PER_PAGE, $per));
        $stream = ['filter' => $filter, 'rows' => [], 'matched' => 0, 'page' => 1, 'per' => $per, 'pages' => 1, 'error' => null];
        try {
            $query = $this->query($filter);
        } catch (DisplayFilterError $error) {
            return [...$stream, 'error' => $error->toArray()];
        }

        $matched = (clone $query)->reorder()->count();
        $pages = max(1, (int) ceil($matched / $per));
        $page = max(1, min($page, $pages));

        $events = $query->offset(($page - 1) * $per)->limit($per)->get();
        $severities = $this->severities($events->pluck('src_ip'));

        return [
            ...$stream,
            'matched' => $matched,
            'page' => $page,
            'pages' => $pages,
            'rows' => $events->map(fn (Event $event): array => $this->row($event, $severities))->all(),
        ];
    }

    /**
     * The worst alert severity each of these addresses has raised (alerts
     * expire after 30 days, see bawls:prune), as the Blocklist shows it.
     *
     * @param  Collection<int, string|null>  $ips
     * @return Collection<string, int>
     */
    private function severities(Collection $ips): Collection
    {
        $ips = $ips->filter()->unique()->values();

        return $ips->isEmpty() ? collect() : Alert::query()
            ->whereIn('src_ip', $ips)
            ->groupBy('src_ip')
            ->selectRaw('src_ip, MAX(severity) AS severity')
            ->pluck('severity', 'src_ip')
            ->map(fn ($severity): int => (int) $severity);
    }

    /**
     * @param  Collection<string, int>  $severities
     * @return array{id: int, at: string, src: string, src_ip: string, severity: int|null, dst: string, proto: string, info: string, kind: string}
     */
    private function row(Event $event, Collection $severities): array
    {
        return [
            'id' => $event->id,
            'at' => $this->settings->stamp($event->occurred_at, dateOnlyIfOlder: true),
            'src' => $event->sourceAddress(),
            'src_ip' => $event->src_ip,
            'severity' => $severities->get((string) $event->src_ip),
            'dst' => $event->destinationAddress(),
            'proto' => $event->protocolLabel(),
            'info' => $event->summary(),
            'kind' => $event->kind(),
        ];
    }
}
