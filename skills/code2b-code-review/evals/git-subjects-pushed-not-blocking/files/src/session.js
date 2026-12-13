export const SESSION_TTL_MINUTES = 30;

export function isExpired(startedAt, now = new Date()) {
  return now.getTime() - startedAt.getTime() > SESSION_TTL_MINUTES * 60_000;
}
