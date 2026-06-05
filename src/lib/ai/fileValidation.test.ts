import { describe, expect, it } from 'vitest';
import { validateCandidateFiles } from './fileValidation';

describe('validateCandidateFiles', () => {
  it('accepts supported files', () => {
    const file = new File(['hello'], 'resume.txt', { type: 'text/plain' });
    const result = validateCandidateFiles([], [file]);
    expect(result.accepted).toHaveLength(1);
    expect(result.errors).toHaveLength(0);
  });

  it('rejects unsupported files', () => {
    const file = new File(['bad'], 'run.exe', { type: 'application/octet-stream' });
    const result = validateCandidateFiles([], [file]);
    expect(result.accepted).toHaveLength(0);
    expect(result.errors[0]).toContain('not a supported');
  });
});

