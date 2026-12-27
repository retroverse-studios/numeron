import { sanitizeDate } from './sanitize.js';
import { unscramble } from './scramble.js';

/** What the Atari 2600 cartridge's QR code and its page put after the # of a link. */
export interface AtariReading {
  /** One birthday, or two when a friend was compared. YYYY-MM-DD. */
  dates: string[];
  /** The name typed on the cartridge, or an empty string. */
  name: string;
}

const LETTERS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ- ';

/**
 * Reads a scrambled link such as `#ZDVU8CET5QKT`. Unscrambled, it is 0 for one
 * birthday or 1 for two, then their digits, then the letters of a name. The part
 * after a # stays in the browser, so none of it is sent to the site.
 */
export function parseAtariLink(hash: string): AtariReading | null {
  if (!/^#[0-9A-Z]{12,44}$/.test(hash)) return null;
  const plain = unscramble(
    [...hash.slice(1)].map((c) => parseInt(c, 36)),
    36,
  );
  const people = plain[0]! + 1;
  const end = 1 + 8 * people;
  const digits = plain.slice(1, end);
  const letters = plain.slice(end);
  if (people > 2 || plain.length < end) return null;
  if (digits.some((d) => d > 9) || letters.some((l) => l >= LETTERS.length)) return null;

  const dates = digits
    .join('')
    .match(/.{8}/g)!
    .map((d) => sanitizeDate(`${d.slice(0, 4)}-${d.slice(4, 6)}-${d.slice(6)}`));
  if (dates.some((d) => !d)) return null;
  const name = letters
    .map((l) => LETTERS[l])
    .join('')
    .trim()
    .toLowerCase()
    .replace(/(^|[ -])[a-z]/g, (c) => c.toUpperCase());
  return { dates: dates as string[], name: /[a-z]/i.test(name) ? name : '' };
}
