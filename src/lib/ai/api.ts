import type { ApiError } from './types';

export class ApiRequestError extends Error {
  code: string;
  requestId: string;
  status: number;

  constructor(message: string, code: string, requestId: string, status: number) {
    super(message);
    this.name = 'ApiRequestError';
    this.code = code;
    this.requestId = requestId;
    this.status = status;
  }
}

function isApiError(value: unknown): value is ApiError {
  if (!value || typeof value !== 'object') return false;
  const candidate = value as { error?: unknown };
  if (!candidate.error || typeof candidate.error !== 'object') return false;
  const detail = candidate.error as { code?: unknown; message?: unknown; request_id?: unknown };
  return typeof detail.code === 'string' && typeof detail.message === 'string';
}

export async function parseJsonResponse<T>(response: Response): Promise<T> {
  const text = await response.text();
  const body: unknown = text ? JSON.parse(text) : {};
  if (!response.ok) {
    if (isApiError(body)) {
      throw new ApiRequestError(
        body.error.message,
        body.error.code,
        body.error.request_id || response.headers.get('x-request-id') || 'unknown',
        response.status
      );
    }
    throw new ApiRequestError('The request could not be completed.', 'REQUEST_FAILED', response.headers.get('x-request-id') || 'unknown', response.status);
  }
  return body as T;
}

export async function postForm<T>(url: string, formData: FormData): Promise<T> {
  const response = await fetch(url, {
    method: 'POST',
    body: formData,
    credentials: 'include'
  });
  return parseJsonResponse<T>(response);
}

