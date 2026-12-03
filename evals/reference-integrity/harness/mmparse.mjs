// Parse every ```mermaid block of a Markdown file. Usage: node mmparse.mjs <file.md>
import { JSDOM } from '/tmp/mm/node_modules/jsdom/lib/api.js';
import fs from 'fs';
const dom = new JSDOM('<!doctype html><html><body></body></html>');
globalThis.window = dom.window; globalThis.document = dom.window.document;
Object.defineProperty(globalThis, 'navigator', { value: dom.window.navigator, configurable: true });
const { default: mermaid } = await import('/tmp/mm/node_modules/mermaid/dist/mermaid.core.mjs');
const md = fs.readFileSync(process.argv[2], 'utf8');
const blocks = [...md.matchAll(/```mermaid\n([\s\S]*?)```/g)].map(m => m[1]);
let bad = 0;
for (const [i, b] of blocks.entries()) {
  try { await mermaid.parse(b); console.log(`block ${i + 1}: ok`); }
  catch (e) { bad++; console.log(`block ${i + 1}: ERROR ${e.message}`); }
}
process.exit(bad ? 1 : 0);
