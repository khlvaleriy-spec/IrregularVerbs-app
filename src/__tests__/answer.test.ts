import { checkAnswer, multiplier, normalise, stars } from '../domain/answer';
import { ALL_VERBS, type Verb } from '../domain/verbs';

const verb = (base: string): Verb => {
  const v = ALL_VERBS.find((x) => x.base === base);
  if (!v) throw new Error(`no verb ${base}`);
  return v;
};

describe('checkAnswer', () => {
  it('accepts every British form', () => {
    expect(checkAnswer(verb('go'), 'past', 'went')).toEqual({ kind: 'correct' });
    expect(checkAnswer(verb('learn'), 'past', 'learnt')).toEqual({ kind: 'correct' });
    expect(checkAnswer(verb('learn'), 'past', 'learned')).toEqual({ kind: 'correct' });
  });

  it('counts an American form but marks it and gives the British one', () => {
    const r = checkAnswer(verb('get'), 'participle', 'gotten');
    expect(r.kind).toBe('american');
    if (r.kind === 'american') {
      expect(r.british).toEqual(['got']);
      expect(r.note).toMatch(/gotten/);
    }
    expect(checkAnswer(verb('fit'), 'past', 'fit').kind).toBe('american');
    expect(checkAnswer(verb('fit'), 'past', 'fitted').kind).toBe('correct');
  });

  it('rejects a wrong form and returns the expected one', () => {
    expect(checkAnswer(verb('go'), 'participle', 'went')).toEqual({ kind: 'wrong', expected: ['gone'] });
  });

  it('ignores case and extra spaces', () => {
    expect(normalise('  Went ')).toBe('went');
    expect(checkAnswer(verb('go'), 'past', ' WENT ').kind).toBe('correct');
  });
});

describe('scoring', () => {
  it('raises the multiplier every 3 right answers up to ×4', () => {
    expect([1, 3, 4, 7, 10, 30].map(multiplier)).toEqual([1, 1, 2, 3, 4, 4]);
  });
  it('gives stars by mistakes', () => {
    expect(stars(3, 0)).toBe(3);
    expect(stars(2, 2)).toBe(2);
    expect(stars(1, 3)).toBe(1);
    expect(stars(0, 3)).toBe(0);
  });
});
