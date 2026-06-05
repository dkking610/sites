-- Backward-compatible reference migration for existing Prisma/Supabase/Postgres deployments.
-- Apply through the repository owner's existing database migration process.

create table if not exists candidate_ai_analyses (
  id uuid primary key default gen_random_uuid(),
  user_id text not null,
  status text not null,
  technical_fit_score integer,
  confidence_score numeric,
  scorecard_json jsonb not null,
  model text not null,
  schema_version text not null,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  reviewed_by text,
  reviewed_at timestamptz,
  reviewer_decision text,
  reviewer_notes text
);

create table if not exists candidate_sources (
  id uuid primary key default gen_random_uuid(),
  analysis_id uuid not null references candidate_ai_analyses(id) on delete cascade,
  source_type text not null,
  original_filename text,
  storage_reference text,
  extraction_status text not null,
  content_hash text not null,
  created_at timestamptz not null default now()
);

create table if not exists coding_assessment_sessions (
  id uuid primary key default gen_random_uuid(),
  user_id text not null,
  challenge_id text not null,
  language text not null,
  status text not null,
  feedback_summary jsonb,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists saved_design_generations (
  id uuid primary key default gen_random_uuid(),
  user_id text not null,
  prompt text not null,
  sanitised_html text not null,
  warnings jsonb not null default '[]'::jsonb,
  model text not null,
  created_at timestamptz not null default now()
);

create table if not exists ai_audit_events (
  id uuid primary key default gen_random_uuid(),
  user_id text not null,
  feature text not null,
  action text not null,
  request_id text,
  metadata jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now()
);

create index if not exists candidate_ai_analyses_user_created_idx on candidate_ai_analyses(user_id, created_at desc);
create index if not exists candidate_sources_analysis_idx on candidate_sources(analysis_id);
create index if not exists coding_assessment_sessions_user_created_idx on coding_assessment_sessions(user_id, created_at desc);
create index if not exists saved_design_generations_user_created_idx on saved_design_generations(user_id, created_at desc);
create index if not exists ai_audit_events_user_created_idx on ai_audit_events(user_id, created_at desc);
