export type ApiError = {
  error: {
    code: string;
    message: string;
    request_id: string;
  };
};

export type SourceSummary = {
  source_id: string;
  source_type: string;
  label: string;
  extraction_status: string;
};

export type CandidateScorecard = {
  candidate_id: string;
  technical_fit_score: number;
  confidence_score: number;
  detected_skills: {
    languages: string[];
    frameworks: string[];
    tools: string[];
    databases: string[];
    cloud_platforms: string[];
    domains: string[];
  };
  experience: {
    estimated_level: 'beginner' | 'intermediate' | 'advanced' | 'unknown';
    estimated_years: number | null;
    projects: Array<{
      name: string;
      description: string;
      technologies: string[];
      evidence_source_ids: string[];
    }>;
    internships: Array<{
      role: string;
      organisation: string | null;
      duration: string | null;
      details: string;
      evidence_source_ids: string[];
    }>;
    employment: Array<{
      role: string;
      organisation: string | null;
      duration: string | null;
      details: string;
      evidence_source_ids: string[];
    }>;
  };
  preferred_tech_stack: string[];
  recommended_internship_tracks: string[];
  strengths: string[];
  development_areas: string[];
  evidence: Array<{
    source_id: string;
    source_type: string;
    short_evidence: string;
    supported_claim: string;
    confidence: number;
  }>;
  suitability_summary: string;
  limitations: string[];
  human_review_required: boolean;
  generated_at: string;
  schema_version: string;
};

export type ScreeningResponse = {
  request_id: string;
  status: 'completed';
  scorecard: CandidateScorecard;
  source_summaries: SourceSummary[];
  audit_id: string;
};

export type StreamEvent = {
  event: string;
  data: Record<string, unknown>;
};

export type FeedbackEntry = {
  id: string;
  event: string;
  severity: 'info' | 'warning' | 'error';
  category: string;
  title: string;
  message: string;
  timestamp: string;
};

