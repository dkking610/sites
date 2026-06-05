export type FileValidationResult = {
  accepted: File[];
  errors: string[];
};

const ACCEPTED_MIME_TYPES = new Set([
  'application/pdf',
  'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
  'text/plain',
  'application/json'
]);

const ACCEPTED_EXTENSIONS = new Set(['.pdf', '.docx', '.txt', '.json']);
const MAX_FILES = 5;
const MAX_BYTES = 10 * 1024 * 1024;

function extensionFor(file: File): string {
  const index = file.name.lastIndexOf('.');
  return index >= 0 ? file.name.slice(index).toLowerCase() : '';
}

export function validateCandidateFiles(currentFiles: File[], incomingFiles: File[]): FileValidationResult {
  const accepted = [...currentFiles];
  const errors: string[] = [];

  for (const file of incomingFiles) {
    if (accepted.length >= MAX_FILES) {
      errors.push('Upload at most five files.');
      break;
    }
    if (file.size > MAX_BYTES) {
      errors.push(`${file.name} is larger than 10 MB.`);
      continue;
    }
    if (!ACCEPTED_MIME_TYPES.has(file.type) || !ACCEPTED_EXTENSIONS.has(extensionFor(file))) {
      errors.push(`${file.name} is not a supported PDF, DOCX, TXT, or JSON file.`);
      continue;
    }
    if (accepted.some((existing) => existing.name === file.name && existing.size === file.size)) {
      errors.push(`${file.name} is already selected.`);
      continue;
    }
    accepted.push(file);
  }

  return { accepted, errors };
}

export const candidateAcceptAttribute = Array.from(ACCEPTED_EXTENSIONS).join(',');

