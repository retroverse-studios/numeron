import { sanitizeDate } from './sanitize.js';

/** What the Atari 2600 cartridge's QR code and its page put after the # of a link. */
export interface AtariReading {
  /** One birthday, or two when a friend was compared. YYYY-MM-DD. */
  dates: string[];
  /** The name typed on the cartridge, or an empty string. */
  name: string;
}

/**
 * Reads `#19900115`, `#1990011519851203` or `#19900115ADA+LOVELACE`. The part
 * after a # stays in the browser, so the dates and the name are not sent to the site.
 */
export function parseAtariLink(hash: string): AtariReading | null {
  const m = /^#(\d{8})(\d{8})?([A-Z+-]{0,24})$/.exec(hash);
  if (!m) return null;
  const dates = [m[1], m[2]]
    .filter((d): d is string => !!d)
    .map((d) => sanitizeDate(`${d.slice(0, 4)}-${d.slice(4, 6)}-${d.slice(6)}`));
  if (dates.some((d) => !d)) return null;
  const name = (m[3] ?? '')
    .replace(/\+/g, ' ')
    .trim()
    .toLowerCase()
    .replace(/(^|[ -])[a-z]/g, (c) => c.toUpperCase());
  return { dates: dates as string[], name: /[a-z]/i.test(name) ? name : '' };
}
