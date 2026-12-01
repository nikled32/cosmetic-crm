import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { listProjects, createProject } from '../api.js'

export default function ProjectsPage() {
  const [projects, setProjects] = useState([])
  const [error, setError] = useState(null)
  const [form, setForm] = useState({ name: '', code: '', description: '' })
  const [busy, setBusy] = useState(false)

  async function refresh() {
    try {
      setProjects(await listProjects())
      setError(null)
    } catch (e) {
      setError(e.message)
    }
  }

  useEffect(() => { refresh() }, [])

  async function onSubmit(e) {
    e.preventDefault()
    if (!form.name || !form.code) return
    setBusy(true)
    try {
      await createProject(form)
      setForm({ name: '', code: '', description: '' })
      await refresh()
    } catch (e) {
      setError(e.message)
    } finally {
      setBusy(false)
    }
  }

  return (
    <div>
      <h1>Проекты</h1>

      <form className="card form" onSubmit={onSubmit}>
        <div className="row">
          <input
            placeholder="Название проекта"
            value={form.name}
            onChange={e => setForm({ ...form, name: e.target.value })}
          />
          <input
            placeholder="Код (уникальный)"
            value={form.code}
            onChange={e => setForm({ ...form, code: e.target.value })}
          />
        </div>
        <input
          placeholder="Описание"
          value={form.description}
          onChange={e => setForm({ ...form, description: e.target.value })}
        />
        <button disabled={busy}>{busy ? 'Создаём…' : 'Создать проект'}</button>
      </form>

      {error && <div className="error">{error}</div>}

      <div className="grid">
        {projects.map(p => (
          <Link key={p.id} to={`/projects/${p.id}`} className="card project-card">
            <div className="project-header">
              <strong>{p.name}</strong>
              <span className={`status status-${p.status}`}>{p.status}</span>
            </div>
            <div className="muted mono">{p.code}</div>
            <div className="muted">{p.description || '—'}</div>
          </Link>
        ))}
        {projects.length === 0 && <div className="muted">Пока нет проектов</div>}
      </div>
    </div>
  )
}