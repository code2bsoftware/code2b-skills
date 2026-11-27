export const SESSION_TTL_MINUTES = 30;

export function isExpired(startedAt, now = new Date()) {
  return now.getTime() - startedAt.getTime() > SESSION_TTL_MINUTES * 60_000;
}

export function isAboutToExpire(startedAt, now = new Date()) {
  const remainingMs = SESSION_TTL_MINUTES * 60_000 - (now.getTime() - startedAt.getTime());
  return remainingMs > 0 && remainingMs < 5 * 60_000;
}
