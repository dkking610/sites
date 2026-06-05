const DANGEROUS_TAGS = new Set(['SCRIPT', 'IFRAME', 'OBJECT', 'EMBED', 'FORM', 'META', 'LINK']);
const URL_ATTRS = new Set(['href', 'src', 'xlink:href']);

export type SanitizedPreview = {
  html: string;
  warnings: string[];
};

function isDangerousUrl(value: string): boolean {
  return /^\s*(javascript|vbscript|data:text\/html):/i.test(value);
}

export function sanitizeHtmlFragment(fragment: string): SanitizedPreview {
  if (typeof window === 'undefined' || typeof DOMParser === 'undefined') {
    return { html: '', warnings: ['Preview sanitisation is available in the browser.'] };
  }

  const warnings = new Set<string>();
  const parser = new DOMParser();
  const doc = parser.parseFromString(`<body>${fragment}</body>`, 'text/html');
  const walker = doc.createTreeWalker(doc.body, NodeFilter.SHOW_ELEMENT);
  const remove: Element[] = [];

  while (walker.nextNode()) {
    const element = walker.currentNode as Element;
    if (DANGEROUS_TAGS.has(element.tagName)) {
      remove.push(element);
      warnings.add(`Removed ${element.tagName.toLowerCase()} element.`);
      continue;
    }
    for (const attr of Array.from(element.attributes)) {
      const name = attr.name.toLowerCase();
      if (name.startsWith('on')) {
        element.removeAttribute(attr.name);
        warnings.add('Removed inline event handler.');
      } else if (URL_ATTRS.has(name) && isDangerousUrl(attr.value)) {
        element.removeAttribute(attr.name);
        warnings.add('Removed dangerous URL.');
      }
    }
  }

  for (const element of remove) element.remove();
  return { html: doc.body.innerHTML, warnings: Array.from(warnings) };
}

