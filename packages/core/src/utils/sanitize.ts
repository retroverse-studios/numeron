/**
 * Input sanitization for NUMERON.
 *
 * Security model: all computation is client-side, no database.
 * Main risks are XSS via rendered user input and malformed share URLs.
 * React's JSX escaping handles most XSS, but we validate at the engine
 * boundary to ensure the engine only processes clean data.
 */

import type { ProfileInput } from '../types.js';
import { scramble, unscramble } from './scramble.js';

const HTML_TAG_RE = /<[^>]*>/g;

// eslint-disable-next-line no-control-regex
const CONTROL_CHARS_KEEP_WHITESPACE = /[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/g;

// eslint-disable-next-line no-control-regex
const CONTROL_CHARS_ALL = /[\x00-\x1F\x7F]/g;

/** Strip HTML tags and control characters */
export function sanitizeName(input: string): string {
  return input
    .replace(HTML_TAG_RE, '')
    .replace(CONTROL_CHARS_KEEP_WHITESPACE, '')
    .trim()
    .slice(0, 200);
}

/** Validate ISO 8601 date string, return null if invalid */
export function sanitizeDate(input: string): string | null {
  const trimmed = input.trim();
  if (!/^\d{4}-\d{2}-\d{2}$/.test(trimmed)) {
    return null;
  }
  const date = new Date(trimmed + 'T00:00:00');
  if (isNaN(date.getTime())) {
    return null;
  }
  const [year, month, day] = trimmed.split('-').map(Number);
  if (date.getFullYear() !== year || date.getMonth() + 1 !== month || date.getDate() !== day) {
    return null;
  }
  return trimmed;
}

/** Extract numeric portion from address for house number calculation */
export function sanitizeAddress(input: string): string {
  return input.replace(HTML_TAG_RE, '').replace(CONTROL_CHARS_ALL, '').trim().slice(0, 300);
}

/** Sanitize arbitrary text for decode mode */
export function sanitizeText(input: string): string {
  return input.replace(HTML_TAG_RE, '').replace(CONTROL_CHARS_KEEP_WHITESPACE, '').slice(0, 10_000);
}

/**
 * Encode a profile input for a share URL. UTF-8 safe and base64url, so the
 * payload survives names with accents/CJK/emoji and can never contain `/`
 * or `+` (a raw base64 payload in a URL path segment breaks routing for
 * some inputs and `btoa` throws on non-Latin-1 characters).
 *
 * It is scrambled, so that the link cannot be read at a glance, and starts with
 * an x. Links made before 2026-12-27 are not, and start with an e.
 */
export function encodeSharePayload(input: ProfileInput): string {
  const bytes = scramble(new TextEncoder().encode(JSON.stringify(input)), 256);
  let binary = '';
  for (const b of bytes) binary += String.fromCharCode(b);
  return 'x' + btoa(binary).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}

/** Decode base64url (or legacy base64) UTF-8 bytes to a string. */
function decodeShareString(encoded: string): string {
  const scrambled = encoded.startsWith('x');
  const b64 = encoded
    .slice(scrambled ? 1 : 0)
    .replace(/-/g, '+')
    .replace(/_/g, '/');
  const padded = b64 + '='.repeat((4 - (b64.length % 4)) % 4);
  const binary = atob(padded);
  let bytes = Uint8Array.from(binary, (c) => c.charCodeAt(0));
  if (scrambled) bytes = Uint8Array.from(unscramble(bytes, 256));
  try {
    return new TextDecoder('utf-8', { fatal: true }).decode(bytes);
  } catch {
    // Legacy links were plain btoa(JSON): Latin-1 bytes
    return binary;
  }
}

/** Validate and parse a share URL payload (base64url JSON; legacy base64 accepted) */
export function parseSharePayload(encoded: string): ProfileInput | null {
  try {
    const json = decodeShareString(encoded);
    const parsed = JSON.parse(json);

    if (typeof parsed !== 'object' || parsed === null) return null;
    if (typeof parsed.fullBirthName !== 'string') return null;
    if (typeof parsed.dateOfBirth !== 'string') return null;

    const result: ProfileInput = {
      fullBirthName: sanitizeName(parsed.fullBirthName),
      dateOfBirth: sanitizeDate(parsed.dateOfBirth) ?? '',
    };

    if (typeof parsed.birthCity === 'string') {
      result.birthCity = sanitizeName(parsed.birthCity);
    }
    if (typeof parsed.preferredName === 'string') {
      result.preferredName = sanitizeName(parsed.preferredName);
    }
    if (typeof parsed.address === 'string') {
      result.address = sanitizeAddress(parsed.address);
    }
    if (typeof parsed.targetDate === 'string') {
      result.targetDate = sanitizeDate(parsed.targetDate) ?? undefined;
    }

    return result.dateOfBirth ? result : null;
  } catch {
    return null;
  }
}
