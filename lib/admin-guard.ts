import crypto from 'crypto';
import { NextResponse } from 'next/server';

/**
 * Guard for operator-only endpoints (subscriber export, engine onboarding).
 *
 * Production: the request must carry `Authorization: Bearer <ADMIN_API_TOKEN>`.
 * If ADMIN_API_TOKEN is unset or shorter than 32 characters, the endpoint is
 * disabled. Every refusal is a 404 so the endpoint's existence is not revealed.
 *
 * Non-production (local dev, test): allowed, so the local admin console works.
 */
export const MIN_ADMIN_TOKEN_LENGTH = 32;

function notFound(): NextResponse {
  return NextResponse.json({ error: 'Not found' }, { status: 404 });
}

function digest(value: string): Buffer {
  return crypto.createHash('sha256').update(value, 'utf8').digest();
}

export function requireAdmin(request: Request): NextResponse | null {
  if (process.env.NODE_ENV !== 'production') return null;

  const expected = process.env.ADMIN_API_TOKEN;
  if (!expected || expected.length < MIN_ADMIN_TOKEN_LENGTH) return notFound();

  const header = request.headers?.get?.('authorization') ?? '';
  const match = /^Bearer\s+(.+)$/i.exec(header.trim());
  if (!match) return notFound();

  // Compare fixed-length digests so the comparison is constant-time.
  return crypto.timingSafeEqual(digest(match[1]), digest(expected)) ? null : notFound();
}
