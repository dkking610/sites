import { describe, expect, it } from 'vitest';
import { sanitizeHtmlFragment } from './htmlSanitizer';

describe('sanitizeHtmlFragment', () => {
  it('removes script tags and event handlers', () => {
    const result = sanitizeHtmlFragment('<section onclick="alert(1)">Safe<script>alert(1)</script></section>');
    expect(result.html).toContain('Safe');
    expect(result.html).not.toContain('script');
    expect(result.html).not.toContain('onclick');
  });

  it('removes dangerous URLs and iframes', () => {
    const result = sanitizeHtmlFragment('<a href="javascript:alert(1)">x</a><iframe src="https://example.com"></iframe>');
    expect(result.html).not.toContain('javascript:');
    expect(result.html).not.toContain('iframe');
  });
});

