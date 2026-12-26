# Coding standards (demo-app)

- Money is formatted only through src/utils/format.ts.
- Every route lives in src/routes and is registered in src/routes/index.ts.
- Production configuration lives in deploy/production.env.
- Schema changes are made only through new numbered SQL files in migrations/.
- Secrets are read only from environment variables, in the module that uses them; never hardcode them.
- Column names are snake_case; a new column needs no default when it is nullable.
- Local variables and parameters use descriptive camelCase names; single-letter names are not allowed outside short loops.
- Exported functions have a one-line JSDoc comment that says what they do.
- Dates in API responses are formatted with `formatDate`; the JSON field is the camelCase form of the column name, `null` when the column is null.
- No automated tests are required in this demo project; checks are a careful read of the diff (no packages are installed).
