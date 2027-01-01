import assert from 'node:assert/strict';
const base='http://127.0.0.1:43129';
for (const path of ['/', '/dashboard', '/courses']) {
  const resp = await fetch(base+path);
  assert.equal(resp.status,200);
  const html = await resp.text();
  assert.match(html,/Public synthetic preview/);
  assert.doesNotMatch(html,/supabase\.co/);
  if (path !== '/') assert.match(html,/DEMO-101/);
}
console.log('3 local synthetic frontend smoke cases passed');
