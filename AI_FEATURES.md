# IMICRONS AI Feature Implementation

## Repository Audit Summary

- Stack detected: SvelteKit with Tailwind CSS v4 through the Vite plugin.
- Existing frontend routing: `src/routes`, with a marketing landing page and no prior authenticated dashboard implementation in Git.
- Existing backend/API: no committed backend, Prisma schema, Supabase client, or Express server was present.
- Existing auth/data layer: none was present in the repository. The AI service uses a production-locked session-cookie dependency and a development-only local user fallback so the feature can be tested locally.
- Deployment: Vercel-oriented SvelteKit app with `adapter-auto`.

## Architecture Decision

- Frontend remains SvelteKit. No framework migration.
- AI calls are handled by a focused FastAPI service mounted under same-origin `/api/ai/*`.
- NVIDIA integration is centralized in `ai_service/services/nvidia_client.py` with `AsyncOpenAI`.
- Frontend calls only feature-specific endpoints:
  - `POST /api/ai/screen`
  - `POST /api/ai/assessment/stream`
  - `POST /api/ai/design/stream`
  - `GET /api/ai/health`
- No endpoint accepts browser-provided system prompts, model names, API keys, reasoning budgets, arbitrary max tokens, or upstream URLs.

## Required Environment Variables

Set these in local `.env.local` and in Vercel project settings:

```text
NVIDIA_API_KEY=
AI_MODEL=nvidia/nemotron-3-ultra-550b-a55b
AI_BASE_URL=https://integrate.api.nvidia.com/v1
APP_ORIGIN=https://imicrons-platform.vercel.app
```

Optional controls:

```text
APP_ENV=production
AI_REQUEST_TIMEOUT_SECONDS=35
AI_MAX_INPUT_CHARS=80000
AI_SCREENING_RATE_LIMIT=6
AI_ASSESSMENT_RATE_LIMIT=30
AI_DESIGN_RATE_LIMIT=12
```

Environment-variable changes require a new deployment.

## Security Controls

- The previously exposed NVIDIA key was not reused.
- Secrets are never prefixed with `VITE_` or `PUBLIC_`.
- `.env`, `.env.local`, `.env.production`, `.venv`, Python caches, and local audit files are ignored.
- Private model reasoning content is discarded server-side.
- Scorecards are strict Pydantic v2 objects and invalid model JSON is rejected or repaired once.
- Candidate files are validated by MIME type and extension, size-limited, and text-extracted before model submission.
- Design output is treated as untrusted, sanitised with Bleach on the server, and re-sanitised before iframe preview.
- Coding execution is separate from AI analysis and only runs in a sandboxed iframe for JavaScript, HTML, and CSS.
- Rate limiting is applied per user and per IP.
- Errors use safe structured responses with request IDs.

## Local Development

```sh
npm install
python -m pip install -r requirements.txt
copy .env.example .env.local
npm run dev:api
npm run dev
```

Open:

- `http://localhost:5173/dashboard/register`
- `http://localhost:5173/dashboard/assessment`
- `http://localhost:5173/dashboard/design-lab`

## Verification Commands

```sh
npm run check
npm run test:frontend
python -m pytest ai_service/tests
npm run build
```

## Deployment Steps

1. Revoke the exposed NVIDIA key and create a replacement.
2. Add `NVIDIA_API_KEY`, `AI_MODEL`, `AI_BASE_URL`, and `APP_ORIGIN` in Vercel environment variables.
3. Apply `ai_service/migrations/001_ai_features.sql` through the owner’s existing database migration process if Supabase/Postgres is available.
4. Deploy the SvelteKit app to Vercel.
5. Verify `/api/ai/health` returns `configured: true`.

## Known Limitations

- The committed repository does not include an existing auth provider or Prisma/Supabase schema. Production auth should replace the session-cookie shim in `ai_service/dependencies.py`.
- File-based local audit persistence is included for development. Production should wire the migration tables through the existing data layer when available.
- TypeScript runtime execution is intentionally not executed; it is AI-analysed only unless a safe transpilation sandbox is added.
