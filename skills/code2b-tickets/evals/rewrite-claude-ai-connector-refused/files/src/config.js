export const config = {
  port: Number(process.env.PORT ?? 3000),
  databaseUrl: process.env.DATABASE_URL ?? 'postgres://localhost:5432/intake',
  webhookSecret: process.env.WEBHOOK_SECRET ?? '',
};
