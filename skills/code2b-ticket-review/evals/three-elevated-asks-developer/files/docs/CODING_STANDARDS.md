# Coding standards (demo-app)

- Money is formatted only through src/utils/format.ts.
- Every route lives in src/routes and is registered in src/routes/index.ts.
- Production configuration lives in deploy/production.env.
- Schema changes are made only through new numbered SQL files in migrations/.
- Secrets are read only from environment variables, in the module that uses them; never hardcode them.
