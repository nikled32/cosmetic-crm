import test from 'node:test'
import assert from 'node:assert/strict'
import { readFile } from 'node:fs/promises'

test('all primary pages are registered in the router', async () => {
  const app = await readFile(new URL('../src/App.jsx', import.meta.url), 'utf8')
  for (const route of ['/', '/projects/:id', '/ingredients', '/calc']) {
    assert.ok(app.includes(`path="${route}"`), `missing route ${route}`)
  }
  assert.match(app, /path="\*"/, 'unknown routes should render an in-app fallback')
})

test('nginx serves the SPA entry point for deep links', async () => {
  const config = await readFile(new URL('../nginx.conf', import.meta.url), 'utf8')
  assert.match(config, /try_files\s+\$uri\s+\$uri\/\s+\/index\.html;/)
  assert.match(config, /location\s+\/api\//)
})
