// First public website editions, in Beijing calendar days. An article keeps
// its first listing when translated or revised. Equal-release items have
// an explicit display order, never a guessed interval between them.
type Article = {
  translationKey: string;
  date: Date;
  publishedAt?: Date;
  lang?: string;
};
type Release = { day: string; batch: number; position: number };
const releases = new Map<string, Release>();
function record(day: string, batch: number, section: string, keys: string[]) {
  keys.forEach((key, position) => releases.set(section + '/' + key, { day, batch, position }));
}

// Initial routes (Pages 43226041207) and bilingual archives (43261633335).
record('2026-11-12', 1, 'notes', ['feynman-periods', 'complex-analysis', 'qft-renormalization']);
record('2026-11-12', 1, 'research', ['feynman-periods']);
record('2026-11-13', 1, 'research', ['quantum-field-theory', 'four-color-theorem', 'riemann-hypothesis']);
record('2026-11-13', 1, 'publications', ['visible-structures-renormalization']);
// Same-day pushes d6dc5e0, 9d46bc4, 136c994 and 3df932c.
record('2026-12-29', 1, 'notes', ['banana-threshold']);
record('2026-12-29', 2, 'notes', ['shuffle-checks', 'mellin-bubble']);
record('2026-12-29', 3, 'notes', ['endpoint-limits', 'direct-sums']);
record('2026-12-29', 4, 'notes', [
  'massive-mom', 'forest-boundaries', 'banana-geometry',
  'energy-characters', 'period-visibility', 'wheel-lookup'
]);

record('2026-12-29', 5, 'notes', ['phase-space-periods', 'measurement-ledger', 'harmonic-conjugates']);

// One simultaneous public release. Position records editorial reading order.
record('2026-12-29', 6, 'notes', [
  'six-loop-qcd-nf4', 'seven-loop-field', 'eight-loop-projection',
  'massive-paths-laurent', 'map-physics', 'weil-windows',
  'six-loop-qed-pilot', 'five-loop-master-inputs', 'completion-openings',
  'six-renormalization-channels', 'high-pole-reconstruction', 'connection-factor',
  'collinear-periods', 'fixed-gram-power', 'nine-edge-elliptic',
  'period-rank-boundaries', 'relative-interface', 'marked-moments',
  'marked-spectators', 'transverse-flux', 'massless-transfer',
  'recursive-descent', 'projective-replacement', 'scalar-interface',
  'numerator-projection', 'moving-mass-window', 'massive-attachment',
  'reflected-graphs', 'cut-variables', 'euclidean-response',
  'mellin-contraction', 'eight-loop-response', 'five-loop-comparison',
  'charge-crossover', 'threshold-sampling', 'compression-planner',
  'comb-compression', 'rust-lookup-benchmark', 'matched-update-scores'
]);

record('2026-12-29', 7, 'notes', ['six-loop-qcd-c072']);

record('2026-12-29', 8, 'notes', [
  'physical-kernel',
  'five-lines',
  'amplitudes',
  'diphoton-rank',
  'angular-weights',
  'off-shell',
  'five-classes',
  'low-energy',
  'sunrise',
  'beam-recovery',
  'finite-distance'
]);

record('2026-12-30', 9, 'notes', ['physical-periods-expanded', 'marked-box']);

// One release in source order, with P01 first.
record('2026-12-30', 10, 'notes', Array.from({ length: 55 }, (_, i) =>
  'physical-periods-p' + String(i + 1).padStart(2, '0')
));

export const workingDraftNotice = 'Unreviewed Working Draft — not peer-reviewed; results may change';

export function draftNotice(translated = false, zh = false) {
  const label = zh ? '机器辅助翻译 · 未审核 · ' : 'Machine-assisted translation · ';
  return (translated ? label : '') + workingDraftNotice;
}

const release = (section: string, item: Article) => releases.get(section + '/' + item.translationKey);
export function firstPublished(section: string, item: Article) {
  const known = release(section, item);
  return known ? new Date(known.day) : item.publishedAt ?? item.date;
}

export function comparePublications(aSection: string, a: Article, bSection: string, b: Article) {
  const x = release(aSection, a);
  const y = release(bSection, b);
  return firstPublished(bSection, b).getTime() - firstPublished(aSection, a).getTime()
    || (y?.batch ?? 0) - (x?.batch ?? 0)
    || (x?.position ?? 0) - (y?.position ?? 0)
    || aSection.localeCompare(bSection, 'en')
    || a.translationKey.localeCompare(b.translationKey, 'en')
    || (a.lang ?? '').localeCompare(b.lang ?? '', 'en');
}

export const newestFirst = (section: string) =>
  (a: { data: Article }, b: { data: Article }) => comparePublications(section, a.data, section, b.data);
