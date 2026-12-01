const BASE = '/api/projects'

async function req(url, opts) {
  const r = await fetch(url, opts)
  if (!r.ok) {
    const text = await r.text()
    throw new Error(`${r.status}: ${text}`)
  }
  return r.status === 204 ? null : r.json()
}

export const listProjects = () => req(`${BASE}/projects`)

export const createProject = (data) =>
  req(`${BASE}/projects`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data)
  })

export const getProject = (id) => req(`${BASE}/projects/${id}`)

export const createProduct = (projectId, data) =>
  req(`${BASE}/projects/${projectId}/products`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data)
  })