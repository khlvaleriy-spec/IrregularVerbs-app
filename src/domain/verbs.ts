import raw from '../data/verbs.json';

export type Form = 'past' | 'participle';
export type Group = 'AAA' | 'ABB' | 'ABA' | 'AAB' | 'ABC';
export type Tier = 'core' | 'extra' | 'rare';

/** A British word in an example and its American equivalent. */
export type UkUsWord = { uk: string; us: string; ru: string };

export type Example = {
  en: string;
  ru: string;
  form: Form;
  topic: string;
  ukus?: UkUsWord[];
};

export type Verb = {
  id: string;
  base: string;
  /** British forms; every one is accepted as correct. */
  past: string[];
  participle: string[];
  ru: string;
  group: Group;
  tier: Tier;
  sourceNo: number | null;
  freqRank?: number;
  note?: string | null;
  /** American forms. Accepted, but shown with a "США" mark and an explanation. */
  us?: Partial<Record<Form, string[]>>;
  usNote?: string;
  usExample?: { en: string; ru: string };
  examples?: Example[];
};

export const ALL_VERBS = raw as Verb[];

/** The v1 set: the most frequent verbs, ordered by frequency. */
export const CORE_VERBS = ALL_VERBS.filter((v) => v.tier === 'core').sort(
  (a, b) => (a.freqRank ?? 999) - (b.freqRank ?? 999),
);

export function formsOf(verb: Verb, form: Form): string[] {
  return form === 'past' ? verb.past : verb.participle;
}

export function usFormsOf(verb: Verb, form: Form): string[] {
  return verb.us?.[form] ?? [];
}

/** Map area of a verb. AAB (beat — beat — beaten) is too small for its own area and joins ABA. */
export type AreaId = 'AAA' | 'ABB' | 'ABA' | 'ABC';
export function areaOf(verb: Verb): AreaId {
  return verb.group === 'AAB' ? 'ABA' : verb.group;
}

export const AREAS: { id: AreaId; name: string; hint: string }[] = [
  { id: 'AAA', name: 'Все формы одинаковые', hint: 'cut — cut — cut' },
  { id: 'ABB', name: 'Вторая и третья совпадают', hint: 'buy — bought — bought' },
  { id: 'ABA', name: 'Первая и третья совпадают', hint: 'come — came — come' },
  { id: 'ABC', name: 'Все три разные', hint: 'go — went — gone' },
];

export type Level = { id: string; area: AreaId; n: number; verbs: Verb[] };

/** Splits each area into levels of at most `maxSize` verbs, keeping sizes even. */
export function buildLevels(verbs: Verb[] = CORE_VERBS, maxSize = 8): Level[] {
  return AREAS.flatMap((area) => {
    const vs = verbs.filter((v) => areaOf(v) === area.id);
    if (!vs.length) return [];
    const count = Math.ceil(vs.length / maxSize);
    const size = Math.ceil(vs.length / count);
    return Array.from({ length: count }, (_, i) => ({
      id: `${area.id}-${i + 1}`,
      area: area.id,
      n: i + 1,
      verbs: vs.slice(i * size, (i + 1) * size),
    }));
  });
}

export function searchVerbs(query: string, verbs: Verb[] = CORE_VERBS): Verb[] {
  const q = query.trim().toLowerCase();
  if (!q) return verbs;
  return verbs.filter((v) =>
    [v.base, ...v.past, ...v.participle, ...usFormsOf(v, 'past'), ...usFormsOf(v, 'participle'), v.ru].some((s) =>
      s.toLowerCase().includes(q),
    ),
  );
}
