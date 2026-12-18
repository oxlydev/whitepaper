// Render the paged HTML whitepaper to PDF with headless Chromium.
//   node scripts/render_pdf.mjs build/oxly-whitepaper-id.html pdf/oxly-whitepaper-id.pdf
import { spawn } from 'node:child_process';
import { writeFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
const here = dirname(fileURLToPath(import.meta.url));
const input = resolve(process.argv[2] || `${here}/oxly-whitepaper-id.html`);
const output = resolve(process.argv[3] || input.replace(/\.html$/, '.pdf'));
const CH = process.env.CHROME || `${process.env.HOME}/.cache/ms-playwright/chromium-1234/chrome-linux64/chrome`;
const port = 9600 + Math.floor(Math.random() * 300);
const chrome = spawn(CH, ['--headless=new', '--no-sandbox', '--disable-gpu', `--remote-debugging-port=${port}`, 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ws;
for (let i = 0; i < 60; i++) {
  try { const t = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(x => x.type === 'page'); ws = new WebSocket(t.webSocketDebuggerUrl); break; } catch { await sleep(250); }
}
await new Promise(r => (ws.onopen = r));
let id = 0; const pending = new Map();
ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } };
const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async x => (await send('Runtime.evaluate', { expression: x, returnByValue: true })).result?.result?.value;
await send('Page.navigate', { url: 'file://' + input });
let ok = false;
for (let i = 0; i < 180; i++) { await sleep(1000); if (await ev('window.__pagedDone === true')) { ok = true; break; } }
if (!ok) { console.error('timeout waiting for Paged.js'); chrome.kill(); process.exit(1); }
await sleep(1500);
const pages = await ev("document.querySelectorAll('.pagedjs_page').length");
const r = await send('Page.printToPDF', { preferCSSPageSize: true, printBackground: true, displayHeaderFooter: false, marginTop: 0, marginBottom: 0, marginLeft: 0, marginRight: 0 });
writeFileSync(output, Buffer.from(r.result.data, 'base64'));
console.log(`wrote ${output} (${pages} pages)`);
chrome.kill(); process.exit(0);
