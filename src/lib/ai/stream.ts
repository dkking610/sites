import type { StreamEvent } from './types';

export type StreamHandlers = {
  onEvent: (event: StreamEvent) => void;
  onError?: (error: Error) => void;
  onDone?: () => void;
};

function parseSseBlock(block: string): StreamEvent | null {
  const lines = block.split(/\r?\n/);
  let event = 'message';
  const dataLines: string[] = [];
  for (const line of lines) {
    if (line.startsWith('event:')) {
      event = line.slice(6).trim();
    } else if (line.startsWith('data:')) {
      dataLines.push(line.slice(5).trimStart());
    }
  }
  if (!dataLines.length) return null;
  const data = JSON.parse(dataLines.join('\n')) as Record<string, unknown>;
  return { event, data };
}

export async function consumeSseResponse(response: Response, handlers: StreamHandlers, signal?: AbortSignal): Promise<void> {
  if (!response.ok) {
    const text = await response.text();
    throw new Error(text || 'The streaming request failed.');
  }
  if (!response.body) {
    throw new Error('The browser could not open the response stream.');
  }

  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let buffer = '';
  try {
    while (true) {
      if (signal?.aborted) {
        await reader.cancel();
        return;
      }
      const { value, done } = await reader.read();
      if (done) break;
      buffer += decoder.decode(value, { stream: true });
      const blocks = buffer.split(/\r?\n\r?\n/);
      buffer = blocks.pop() || '';
      for (const block of blocks) {
        if (!block.trim()) continue;
        const parsed = parseSseBlock(block);
        if (parsed) {
          handlers.onEvent(parsed);
          if (parsed.event === 'done') handlers.onDone?.();
        }
      }
    }
    buffer += decoder.decode();
    if (buffer.trim()) {
      const parsed = parseSseBlock(buffer);
      if (parsed) handlers.onEvent(parsed);
    }
    handlers.onDone?.();
  } catch (error) {
    if (!signal?.aborted) {
      handlers.onError?.(error instanceof Error ? error : new Error('The stream could not be read.'));
    }
  } finally {
    reader.releaseLock();
  }
}

export async function postJsonStream(url: string, body: Record<string, unknown>, signal: AbortSignal): Promise<Response> {
  return fetch(url, {
    method: 'POST',
    credentials: 'include',
    headers: {
      'Content-Type': 'application/json',
      Accept: 'text/event-stream'
    },
    body: JSON.stringify(body),
    signal
  });
}

