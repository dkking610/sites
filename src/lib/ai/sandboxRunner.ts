export type RunnerLanguage = 'javascript' | 'typescript' | 'html' | 'css';

function escapeHtml(value: string): string {
  return value
    .replaceAll('&', '&amp;')
    .replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;')
    .replaceAll('"', '&quot;')
    .replaceAll("'", '&#039;');
}

export function buildRunnerSrcdoc(code: string, language: RunnerLanguage, runId: string): string {
  const encodedCode = JSON.stringify(code);
  const encodedRunId = JSON.stringify(runId);
  if (language === 'html') {
    return `<!doctype html><html><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src data:; style-src 'unsafe-inline';"><style>body{font:14px system-ui;margin:16px;color:#e5e7eb;background:#020617}</style></head><body>${code}</body></html>`;
  }
  if (language === 'css') {
    return `<!doctype html><html><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline';"><style>${code}</style></head><body><main class="preview"><h1>CSS preview</h1><p>Runtime preview uses this sample document.</p><button>Focusable action</button></main></body></html>`;
  }
  if (language === 'typescript') {
    return `<!doctype html><html><body><script>parent.postMessage({source:'imicrons-runner',runId:${encodedRunId},type:'error',message:'TypeScript is analysed by AI here. Runtime execution supports JavaScript, HTML, and CSS.'}, '*');<\/script></body></html>`;
  }
  return `<!doctype html><html><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline';"><script>
const runId=${encodedRunId};
const code=${encodedCode};
const send=(payload)=>parent.postMessage({source:'imicrons-runner',runId,...payload}, '*');
const original={log:console.log,warn:console.warn,error:console.error};
for (const level of ['log','warn','error']) {
  console[level]=(...args)=>send({type:level,message:args.map((item)=>String(item)).join(' ')});
}
try {
  const result = Function('"use strict";\\n' + code)();
  Promise.resolve(result).then((value)=>send({type:'done',message:value === undefined ? 'Completed without return value.' : String(value)})).catch((error)=>send({type:'error',message:String(error && error.message ? error.message : error)}));
} catch (error) {
  send({type:'error',message:String(error && error.message ? error.message : error)});
}
setTimeout(()=>send({type:'done',message:'Sandbox finished.'}), 0);
<\/script></head><body><pre>${escapeHtml(code)}</pre></body></html>`;
}

