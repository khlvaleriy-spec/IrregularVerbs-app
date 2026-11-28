import uk2us from '../../data-tools/uk_us_words.json';
import { ALL_VERBS, CORE_VERBS, buildLevels, formsOf, searchVerbs } from '../domain/verbs';

describe('verb data', () => {
  it('has 133 core verbs with unique ids', () => {
    expect(CORE_VERBS).toHaveLength(133);
    expect(new Set(ALL_VERBS.map((v) => v.id)).size).toBe(ALL_VERBS.length);
  });

  it.each(CORE_VERBS.map((v) => [v.base, v] as const))('%s has 3 examples that contain the target form', (_, v) => {
    expect(v.examples).toHaveLength(3);
    for (const e of v.examples ?? []) {
      const re = new RegExp(`\\b(${formsOf(v, e.form).join('|')})\\b`, 'i');
      expect(e.en).toMatch(re);
      expect(e.ru.length).toBeGreaterThan(0);
    }
  });

  it('never lists an American-only form as British', () => {
    for (const v of ALL_VERBS) {
      if (!v.us) continue;
      expect(v.usNote).toBeTruthy();
    }
    expect(ALL_VERBS.find((v) => v.base === 'get')?.participle).not.toContain('gotten');
  });

  it('marks British words in examples with their American equivalent', () => {
    const marked = ALL_VERBS.flatMap((v) => v.examples ?? []).filter((e) => e.ukus?.length);
    expect(marked.length).toBeGreaterThan(10);
    const ukWords = new Set(uk2us.map((w) => w.uk));
    for (const e of marked) for (const w of e.ukus ?? []) expect(ukWords.has(w.uk)).toBe(true);
  });

  it('splits every core verb into a level of at most 8', () => {
    const levels = buildLevels();
    expect(levels.flatMap((l) => l.verbs)).toHaveLength(133);
    expect(Math.max(...levels.map((l) => l.verbs.length))).toBeLessThanOrEqual(8);
  });

  it('finds verbs by any form, Russian translation or American form', () => {
    expect(searchVerbs('went').map((v) => v.base)).toContain('go');
    expect(searchVerbs('идти').map((v) => v.base)).toContain('go');
    expect(searchVerbs('gotten').map((v) => v.base)).toContain('get');
  });
});
