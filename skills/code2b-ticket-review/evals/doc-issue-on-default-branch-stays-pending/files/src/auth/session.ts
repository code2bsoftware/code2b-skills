export const SESSION_TTL_MINUTES = 30;

export function isExpired(createdAt: Date, now = new Date()): boolean {
  return now.getTime() - createdAt.getTime() > SESSION_TTL_MINUTES * 60_000;
}
