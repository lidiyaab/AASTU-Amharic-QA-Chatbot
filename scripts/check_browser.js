// Run node scripts/check_browser.js from repository root.
const fs = require('fs');
const html = fs.readFileSync('index.html','utf8');
const model = JSON.parse(html.match(/<script[^>]*id="model"[^>]*>([\s\S]*?)<\/script>/)[1]);
const tests = JSON.parse(fs.readFileSync('results/browser_test_inputs.json','utf8'));
let code = html.split('<script>').pop().split('const $=')[0];
code = code.replace("JSON.parse(document.getElementById('model').textContent)", 'model');
const run = new Function('model','tests',code + `\nreturn tests.map(t=>({expected:t.improved_prediction,actual:predict(t.question).intent}));`);
const r=run(model,tests);
const correct=r.filter(x=>x.expected===(x.actual==='ambiguous'?'unknown':x.actual)).length;
console.log(`Browser parity: ${correct}/${r.length}`);
if(correct!==r.length)process.exit(1);
