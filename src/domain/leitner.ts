/** Leitner boxes 1–5; a right answer moves a verb up a box, a mistake sends it back to box 1. */
export const INTERVAL_DAYS = [1, 2, 4, 8, 16] as const;

export type Card = { box: number; due: string };

/** Dates are local calendar days in ISO form, YYYY-MM-DD. */
export function addDays(day: string, n: number): string {
  const d = new Date(`${day}T12:00:00Z`);
  d.setUTCDate(d.getUTCDate() + n);
  return d.toISOString().slice(0, 10);
}

export function review(card: Card | undefined, correct: boolean, today: string): Card {
  if (!correct) return { box: 1, due: addDays(today, 1) };
  const box = Math.min(5, (card?.box ?? 0) + 1);
  return { box, due: addDays(today, INTERVAL_DAYS[box - 1]) };
}

export function isDue(card: Card, today: string): boolean {
  return card.due <= today;
}
