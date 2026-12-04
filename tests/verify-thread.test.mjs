import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import test from 'node:test';

const ROOT = path.resolve(import.meta.dirname, '..');
const threadMd = fs.readFileSync(path.join(ROOT, 'THREAD.md'), 'utf8');

function extractPosts(md) {
  const sections = md.split(/^### Post \d+.*$/m).slice(1);
  return sections.map((sec) => sec.split(/\r?\n---\r?\n/)[0].trim()).filter(Boolean);
}

function xWeightedLength(post) {
  // X counts every URL as 23 characters via t.co
  return post.replace(/https?:\/\/\S+/g, 'x'.repeat(23)).length;
}

test('X thread meets minimum post count and strict 280-char limit per post', () => {
  const posts = extractPosts(threadMd);
  assert.ok(posts.length >= 3, `Expected at least 3 posts, found ${posts.length}`);
  posts.forEach((post, i) => {
    const len = xWeightedLength(post);
    assert.ok(len <= 280, `Post ${i + 1} exceeds 280 chars (${len} chars):\n${post}`);
  });
});

test('X thread satisfies every Superteam Earn brief requirement', () => {
  assert.match(threadMd, /@annaos_ai/, 'Must tag @annaos_ai');
  assert.match(threadMd, /https:\/\/annaos\.ai\//, 'Must include waitlist link https://annaos.ai/');
  assert.match(threadMd, /Causis Research/i, 'Must mention Causis Research');
  assert.match(threadMd, /private preview/i, 'Must state private preview status');
  assert.match(threadMd, /waitlist/i, 'Must include waitlist CTA');
  assert.match(threadMd, /bounty|Paid Partnership/i, 'Must include competition/disclosure note');
  assert.doesNotMatch(threadMd, /I used Anna|after using Anna/i, 'Must not falsely claim hands-on usage');
});

test('Original visual assets (PNG + SVG) exist and are non-empty', () => {
  const expectedAssets = [
    'assets/01-fragmented-ai-vs-anna.png',
    'assets/02-how-anna-works-flow.png',
    'assets/01-fragmented-ai-vs-anna.svg',
    'assets/02-how-anna-works-flow.svg',
  ];
  for (const rel of expectedAssets) {
    const full = path.join(ROOT, rel);
    assert.ok(fs.existsSync(full), `Missing visual asset: ${rel}`);
    assert.ok(fs.statSync(full).size > 1000, `Asset too small: ${rel}`);
  }
});
