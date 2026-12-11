// Reads the built page on stdin and prints the verified data arrays as JSON (used by tools/seo_geo.py). Nothing is written to the page.
const vm = require('vm');
const h = require('fs').readFileSync(0, 'utf8');
function grab(startMarker, open, close) {
  const i = h.indexOf(startMarker);
  if (i < 0) throw new Error('marker not found: ' + startMarker);
  let j = h.indexOf(open, i), depth = 0, k = j, inStr = null, esc = false;
  for (; k < h.length; k++) {
    const c = h[k];
    if (inStr) { if (esc) esc = false; else if (c === '\\') esc = true; else if (c === inStr) inStr = null; continue; }
    if (c === '"' || c === "'" || c === '`') { inStr = c; continue; }
    if (c === open) depth++;
    else if (c === close) { depth--; if (depth === 0) break; }
  }
  return h.slice(j, k + 1);
}
const ctx = {};
vm.createContext(ctx);
const ERAS = vm.runInContext('(' + grab('const ERAS = [', '[', ']') + ')', ctx);
const CANON_OPTIONS = vm.runInContext('(' + grab('const CANON_OPTIONS = [', '[', ']') + ')', ctx);
const CANON_CATHOLIC = vm.runInContext('(' + grab('const CANON_CATHOLIC = [', '[', ']') + ')', ctx);
ctx.CANON_CATHOLIC = CANON_CATHOLIC;
const CANON_SETS = vm.runInContext('(' + grab('const CANON_SETS = {', '{', '}') + ')', ctx);
const CANON_BLOCK_BOOK = vm.runInContext('(' + grab('const CANON_BLOCK_BOOK = {', '{', '}') + ')', ctx);
const CANON_BOOK_NAMES = vm.runInContext('(' + grab('const CANON_BOOK_NAMES = {', '{', '}') + ')', ctx);
process.stdout.write(JSON.stringify({ ERAS, CANON_OPTIONS, CANON_SETS, CANON_BLOCK_BOOK, CANON_BOOK_NAMES }));
