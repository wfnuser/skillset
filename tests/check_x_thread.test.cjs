// Run with node --test tests/check_x_thread.test.cjs after the setup in references/x.md.
'use strict'
const { test } = require('node:test')
const assert = require('node:assert/strict')
const { spawnSync } = require('node:child_process')
const path = require('node:path')
const script = path.resolve(__dirname, '../skills/social-publishing/scripts/check_x_thread.cjs')

function check(posts, ...options) {
  return spawnSync(process.execPath, [script, ...options], {
    input: JSON.stringify(posts), encoding: 'utf8'
  })
}

test('the standard limit applies to each post independently', () => {
  const r = check(['字'.repeat(140), '字'.repeat(140) + 'a', 'abc'])
  assert.equal(r.status, 1, r.stderr)
  assert.equal(r.stdout, '#1 280/280 0 left\n#2 281/280 over by 1\n#3 3/280 277 left\n')
  assert.equal(r.stderr, '')
})

test('normalizes line breaks and counts CJK, combined emoji, accents and URLs', () => {
  const r = check(['中A👨‍👩‍👧‍👦e\u0301\r\nhttps://example.org/a/longer/path?test=123'])
  assert.equal(r.status, 0, r.stderr)
  assert.match(r.stdout, /#1 30\/280/)
  assert.doesNotMatch(r.stdout, /example/)
})

test('reserve a link and one separator only on the final post', () => {
  for (const last of ['a'.repeat(257), 'a'.repeat(257) + '\n']) {
    const r = check(['a', last], '--reserve-link')
    assert.equal(r.status, 1, r.stderr)
    assert.equal(r.stdout, '#1 1/280 279 left\n#2 281/280 over by 1 (link reserved)\n')
  }
  assert.match(check([''], '--reserve-link').stdout, /#1 23\/280/)
})

test('thread visibility and media checks are separate from length errors', () => {
  const r = check(['a', 'b', '', 'd'])
  assert.equal(r.status, 0, r.stderr)
  assert.match(r.stderr, /collapse/)
  assert.match(r.stdout, /#3 0\/280 empty text, verify attached media/)
})

test('bad input fails without echoing drafts', () => {
  for (const input of [[], { post: 'private' }, ['private', 123]]) {
    const r = check(input)
    assert.equal(r.status, 2)
    assert.doesNotMatch(r.stderr + r.stdout, /private/)
  }
})
