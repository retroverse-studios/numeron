import { describe, it, expect } from 'vitest';
import { parseAtariLink } from '../utils/atari-link.js';

describe('parseAtariLink', () => {
  it('reads one birthday, two birthdays, and a name', () => {
    expect(parseAtariLink('#19900115')).toEqual({ dates: ['1990-01-15'], name: '' });
    expect(parseAtariLink('#1990011519851203')).toEqual({
      dates: ['1990-01-15', '1985-12-03'],
      name: '',
    });
    expect(parseAtariLink('#18151210')).toEqual({ dates: ['1815-12-10'], name: '' });
    expect(parseAtariLink('#19900115ADA+LOVELACE')).toEqual({
      dates: ['1990-01-15'],
      name: 'Ada Lovelace',
    });
    expect(parseAtariLink('#19900115MARY-JANE')?.name).toBe('Mary-Jane');
  });

  it('refuses anything else', () => {
    for (const bad of [
      '',
      '#',
      '#1990',
      '#19900231',
      '#19901301',
      '#1990011519850231',
      '#19900115<b>',
      '#19900115ada',
      '#19900115' + 'A'.repeat(25),
    ])
      expect(parseAtariLink(bad), bad).toBeNull();
  });

  it('treats a name of dashes and spaces as no name', () => {
    expect(parseAtariLink('#19900115+-+')?.name).toBe('');
  });
});
