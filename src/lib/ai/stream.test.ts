import { describe, expect, it } from 'vitest';
import { consumeSseResponse } from './stream';

function streamFromChunks(chunks: string[]): ReadableStream<Uint8Array> {
  return new ReadableStream({
    start(controller) {
      for (const chunk of chunks) controller.enqueue(new TextEncoder().encode(chunk));
      controller.close();
    }
  });
}

describe('consumeSseResponse', () => {
  it('handles split chunks and multiple events', async () => {
    const events: string[] = [];
    const response = new Response(
      streamFromChunks([
        'event: suggestion\ndata: {"message":"hel',
        'lo"}\n\n',
        'event: done\ndata: {"request_id":"r1"}\n\n'
      ]),
      { status: 200 }
    );

    await consumeSseResponse(response, {
      onEvent: (event) => events.push(event.event)
    });

    expect(events).toEqual(['suggestion', 'done']);
  });
});
