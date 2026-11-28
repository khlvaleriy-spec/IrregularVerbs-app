import { type Form, type Verb, formsOf, usFormsOf } from './verbs';

export type Verdict =
  /** A British form. */
  | { kind: 'correct' }
  /** An American form: counted as correct, shown with the "США" mark and the British form. */
  | { kind: 'american'; british: string[]; note?: string }
  | { kind: 'wrong'; expected: string[] };

export function normalise(input: string): string {
  return input
    .trim()
    .toLowerCase()
    .replace(/[’`]/g, "'")
    .replace(/\s+/g, ' ');
}

export function checkAnswer(verb: Verb, form: Form, input: string): Verdict {
  const a = normalise(input);
  const british = formsOf(verb, form);
  if (british.includes(a)) return { kind: 'correct' };
  if (usFormsOf(verb, form).includes(a)) return { kind: 'american', british, note: verb.usNote };
  return { kind: 'wrong', expected: british };
}

/** Points for an answer: 10 × streak multiplier (1–4, +1 every 3 right answers in a row). */
export function multiplier(streak: number): number {
  return Math.min(4, 1 + Math.floor(Math.max(0, streak - 1) / 3));
}

/** Stars for a finished level: 3 with no mistakes, 2 with up to 2, 1 for any pass. */
export function stars(livesLeft: number, mistakes: number): 0 | 1 | 2 | 3 {
  if (livesLeft <= 0) return 0;
  if (mistakes === 0) return 3;
  return mistakes <= 2 ? 2 : 1;
}
