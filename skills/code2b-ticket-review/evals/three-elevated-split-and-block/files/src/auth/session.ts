export const SESSION_TTL_MINUTES = 30;

// Secret used to sign session cookies.
export function getSessionSecret(): string {
  const secret = process.env.SESSION_SECRET;
  if (!secret) throw new Error('SESSION_SECRET is not set');
  return secret;
}

export function isExpired(createdAt: Date, now = new Date()): boolean {
  return now.getTime() - createdAt.getTime() > SESSION_TTL_MINUTES * 60_000;
}
