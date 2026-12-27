import { describe, it, expect } from 'vitest';
import { parseAtariLink } from '../utils/atari-link.js';
import { scramble, unscramble } from '../utils/scramble.js';

// The links here were made by tools/qr.py of the Atari 2600 version, which its cartridge is tested against.
describe('parseAtariLink', () => {
  it('reads one birthday, two birthdays, and a name', () => {
    expect(parseAtariLink('#7MZ6T1G9AR1G')).toEqual({ dates: ['1990-01-15'], name: '' });
    expect(parseAtariLink('#7MZ7U2ICEXATRAB7IV2N')).toEqual({
      dates: ['1990-01-15', '1985-12-03'],
      name: '',
    });
    expect(parseAtariLink('#7MZ6T0756FLR')).toEqual({ dates: ['1815-12-10'], name: '' });
    expect(parseAtariLink('#7MZ6T1G9AR1G7BRPBGQ5WMTT')).toEqual({
      dates: ['1990-01-15'],
      name: 'Ada Lovelace',
    });
    expect(parseAtariLink('#7MZ6T1G9AR1GJKHOYOCNF')?.name).toBe('Mary-Jane');
    expect(parseAtariLink('#7MZ7U2ICEXATRAB7IV2NIK7P9G5EUZD76JQWF51GLM2N')).toEqual({
      dates: ['1990-01-15', '1985-12-03'],
      name: 'A' + 'a'.repeat(23),
    });
  });

  it('refuses anything else', () => {
    for (const bad of [
      '',
      '#',
      '#1990',
      '#19900115',
      '#7MZ6T1G9AS4F',
      '#7MZ6T1G9BU3F',
      '#7MZ7U2ICEXATRAB7HU4M',
      '#7MZ7U2ICEXATRAB7IV2',
      '#7mz6t1g9ar1g',
      '#7MZ6T1G9AR1G<b>',
      '#7MZ7U2ICEXATRAB7IV2NIK7P9G5EUZD76JQWF51GLM2NA',
    ])
      expect(parseAtariLink(bad), bad).toBeNull();
  });

  it('treats a name of dashes and spaces as no name', () => {
    expect(parseAtariLink('#7MZ6T1G9AR1GYPW')?.name).toBe('');
  });
});

describe('scramble', () => {
  it('comes back, whatever the key, and is another one each time', () => {
    const plain = Array.from({ length: 60 }, (_, i) => (i * 7) % 36);
    const made = Array.from({ length: 50 }, () => scramble(plain, 36));
    for (const m of made) expect(unscramble(m, 36)).toEqual(plain);
    expect(new Set(made.map(String)).size).toBeGreaterThan(45);
  });
});
