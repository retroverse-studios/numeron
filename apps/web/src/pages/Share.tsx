import { useEffect } from 'react';
import { useLocation, useParams, Link, useNavigate } from 'react-router-dom';
import { parseSharePayload } from '@numeron/core';
import { useStore } from '../store';

export function Share() {
  // After a #, which a browser does not send to the site. Links made before 2026-12-27 have it in the path.
  const { encoded: old } = useParams<{ encoded: string }>();
  const { hash } = useLocation();
  const encoded = hash.slice(1) || old;
  const navigate = useNavigate();
  const { generateProfiles, profileInput } = useStore();

  useEffect(() => {
    if (!encoded) return;

    const input = parseSharePayload(encoded);
    if (input) {
      generateProfiles(input);
      navigate('/profile', { replace: true });
    }
  }, [encoded, generateProfiles, navigate]);

  // If we're still here, the payload was invalid
  if (!encoded || !profileInput) {
    return (
      <div className="max-w-2xl mx-auto text-center py-16 space-y-4">
        <p className="font-terminal text-sm text-[var(--accent)]">{'> '}INVALID SHARE LINK</p>
        <p className="font-body text-xs text-[var(--text-secondary)]">
          The encoded profile data could not be parsed. It may be corrupted or incomplete.
        </p>
        <Link
          to="/"
          className="inline-block font-terminal text-xs text-[var(--accent)] border border-[var(--accent)]
            px-4 py-2 hover:bg-[var(--accent)] hover:text-[var(--bg-primary)] transition-colors"
        >
          [ START FRESH ]
        </Link>
      </div>
    );
  }

  return null;
}
