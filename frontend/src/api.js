// Базовые URL. Обрати внимание: здесь уже есть /ingredients и /calc
const BASE_PROJECTS = '/api/projects'
const BASE_INGREDIENTS = '/api/ingredients'
const BASE_CALC = '/api/calc'

async function req(url, opts) {
  const r = await fetch(url, opts)
  if (!r.ok) {
    const text = await r.text()
    throw new Error(`${r.status}: ${text}`)
  }
  return r.status === 204 ? null : r.json()
}

// === ПРОЕКТЫ ===
export const listProjects = () => req(`${BASE_PROJECTS}`)
export const createProject = (data) =>
  req(`${BASE_PROJECTS}`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) })
export const getProject = (id) => req(`${BASE_PROJECTS}/${id}`)
export const createProduct = (projectId, data) =>
  req(`${BASE_PROJECTS}/${projectId}/products`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) })

// === ИНГРЕДИЕНТЫ ===
// ВАЖНО: никаких /ingredients в конце! BASE_INGREDIENTS уже содержит его.
export const listIngredients = () => req(`${BASE_INGREDIENTS}`)
export const createIngredient = (data) =>
  req(`${BASE_INGREDIENTS}`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data)
  })

// === КАЛЬКУЛЯТОР ===
// ВАЖНО: никаких /calculate в базовом URL, добавляем только к конкретному вызову
export const calculateCost = (lines) =>
  req(`${BASE_CALC}/calculate`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ lines })
  })