import { useEffect, useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import { getProject, createProduct } from '../api.js'

export default function ProjectCard() {
  const { id } = useParams()
  const [project, setProject] = useState(null)
  const [error, setError] = useState(null)
  const [form, setForm] = useState({ name: '', category: '', version: 'v0.1' })
  const [busy, setBusy] = useState(false)

  async function refresh() {
    try {
      setProject(await getProject(id))
      setError(null)
    } catch (e) {
      setError(e.message)
    }
  }

  useEffect(() => { refresh() }, [id])

  async function onSubmit(e) {
    e.preventDefault()
    if (!form.name) return
    setBusy(true)
    try {
      await createProduct(id, form)
      setForm({ name: '', category: '', version: 'v0.1' })
      await refresh()
    } catch (e) {
      setError(e.message)
    } finally {
      setBusy(false)
    }
  }

  if (error) return <div className="error">{error}</div>
  if (!project) return <div className="muted">Загрузка…</div>

  return (
    <div>
      <Link to="/" className="back">← к проектам</Link>
      <h1>{project.name}</h1>
      <div className="muted mono">{project.code} · {project.status}</div>
      <p>{project.description || '—'}</p>

      <h2>Продукты</h2>

      <form className="card form" onSubmit={onSubmit}>
        <div className="row">
          <input
            placeholder="Название продукта"
            value={form.name}
            onChange={e => setForm({ ...form, name: e.target.value })}
          />
          <input
            placeholder="Категория (крем, сыворотка, ...)"
            value={form.category}
            onChange={e => setForm({ ...form, category: e.target.value })}
          />
          <input
            placeholder="Версия"
            value={form.version}
            onChange={e => setForm({ ...form, version: e.target.value })}
          />
        </div>
        <button disabled={busy}>{busy ? 'Добавляем…' : 'Добавить продукт'}</button>
      </form>

      <div className="grid">
        {project.products.map(prod => (
          <div key={prod.id} className="card product-card">
            <div className="project-header">
              <strong>{prod.name}</strong>
              <span className="mono muted">{prod.version}</span>
            </div>
            <div className="muted">{prod.category || '—'}</div>
            <div className="muted">{prod.description || '—'}</div>
          </div>
        ))}
        {project.products.length === 0 && <div className="muted">Продуктов пока нет</div>}
      </div>
    </div>
  )
}