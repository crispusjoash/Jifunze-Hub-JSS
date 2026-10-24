// Summarises a shot.js playthrough output file: prints only non-passing items.
const t = require('fs').readFileSync(process.argv[2], 'utf8'), i = t.indexOf('eval =>');
if (i < 0) { console.log('NO RESULT\n' + t.slice(-600)); process.exit(); }
const line = t.slice(i + 7).trim().split(/\r?\n/)[0];
let j;
try { j = JSON.parse(line); if (typeof j === 'string') j = JSON.parse(j); } catch (e) { console.log('parse fail', line.slice(0, 300)); process.exit(); }
const o = j.out || [];
console.log(o.length, 'items');
o.filter((x) => !/^ok$|results (\d+) \/ \1\b/.test(x[1])).forEach((x) => console.log(JSON.stringify(x).slice(0, 320)));
console.log('keys', Object.keys(j).join(','), j.err ? 'ERR ' + JSON.stringify(j.err).slice(0, 400) : '');
