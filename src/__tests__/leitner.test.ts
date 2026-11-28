import { addDays, isDue, review } from '../domain/leitner';

describe('Leitner boxes', () => {
  const today = '2026-11-28';
  it('moves a new verb to box 1 for tomorrow', () => {
    expect(review(undefined, true, today)).toEqual({ box: 1, due: '2026-11-29' });
  });
  it('doubles the interval up to 16 days', () => {
    let card = review(undefined, true, today);
    for (let i = 0; i < 6; i++) card = review(card, true, today);
    expect(card).toEqual({ box: 5, due: addDays(today, 16) });
  });
  it('sends a mistake back to box 1', () => {
    expect(review({ box: 4, due: today }, false, today)).toEqual({ box: 1, due: '2026-11-29' });
  });
  it('handles month and year ends', () => {
    expect(addDays('2026-12-31', 1)).toBe('2027-01-01');
    expect(isDue({ box: 1, due: today }, today)).toBe(true);
    expect(isDue({ box: 1, due: '2026-11-29' }, today)).toBe(false);
  });
});
