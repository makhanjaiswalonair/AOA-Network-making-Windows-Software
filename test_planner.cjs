const assert = require('node:assert/strict');
const html = require('fs').readFileSync('planner.html','utf8');
const {solve,examples,diagram} = require('node:vm').runInNewContext(
  html.split('<script>')[1].split('const el=')[0] + '({solve,examples,diagram})');
const a = solve(examples[0]);
assert.equal(a.duration,8);
assert.equal(a.list.map(t=>t.float).join(), '0,0,3,0,0,0');
assert.equal(diagram(a.list).includes('NaN'),false);
const b = solve(examples[1]);
assert.equal(b.duration,9);
assert(b.list.every(t=>t.float===0));
assert.equal(solve('A|a|1\nB|b|5').list[0].float,4);
for(const bad of ['', 'A|x|0', 'A|x|1|A', 'A|x|1\nA|y|2', 'A|x|1\nB|y|2|A,A'])
  assert.throws(()=>solve(bad));
console.log('Planner checks passed');
const steel = days => solve(examples[0].replace('steel | 2', 'steel | '+days));
assert.equal(steel(5).duration, 8);
assert.equal(steel(5).list[2].float, 0);
assert.equal(steel(6).duration, 9);
const wiring = examples[1].replace('Wiring | 3','Wiring | 2');
assert.equal(solve(wiring).duration,9);
assert.equal(solve(wiring.replace('Plumbing | 3','Plumbing | 2')).duration,8);
