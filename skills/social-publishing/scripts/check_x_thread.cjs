#!/usr/bin/env node
'use strict'

// Read only stdin. Never send drafts to a service or echo their text in errors.
const fs = require('node:fs')
const path = require('node:path')
const os = require('node:os')
const limit = 280
const usage = 'Usage: node check_x_thread.cjs [--reserve-link] < posts.json'
const args = process.argv.slice(2)
if (args.length === 1 && args[0] === '--help') {
  console.log(usage)
  process.exit(0)
}
if (args.length && (args.length !== 1 || args[0] !== '--reserve-link')) {
  console.error(usage)
  process.exit(2)
}
let posts
try {
  posts = JSON.parse(fs.readFileSync(0, 'utf8'))
  if (!Array.isArray(posts) || !posts.length || posts.some(s => typeof s !== 'string')) {
    throw new Error()
  }
} catch {
  console.error('Expected a nonempty JSON array of post strings on stdin.')
  process.exit(2)
}

let parseTweet
try {
  const cache = process.env.XDG_CACHE_HOME || path.join(os.homedir(), '.cache')
  const prefix = path.join(cache, 'skillset', 'x-text')
  parseTweet = require(require.resolve('twitter-text', { paths: [prefix, __dirname] })).parseTweet
} catch {
  console.error('Missing twitter-text. See references/x.md or check the standard counter in X.')
  process.exit(2)
}

if (posts.length >= 4) {
  console.warn('Thread may collapse. Make the first post useful without opening the rest.')
}
for (const [i, original] of posts.entries()) {
  const reserve = args.length && i === posts.length - 1
  let text = original.replace(/\r\n?/g, '\n')
  if (reserve) text += (text && !text.endsWith('\n') ? '\n' : '') + 'https://example.org/'
  const { weightedLength, valid } = parseTweet(text)
  const left = limit - weightedLength
  let result = left < 0 ? 'over by ' + (-left) : left + ' left'
  if (!text.trim()) result = 'empty text, verify attached media'
  else if (!valid && left >= 0) result = 'invalid text'
  if (left < 0 || (text.trim() && !valid)) process.exitCode = 1
  console.log('#' + (i + 1), weightedLength + '/' + limit, result + (reserve ? ' (link reserved)' : ''))
}
