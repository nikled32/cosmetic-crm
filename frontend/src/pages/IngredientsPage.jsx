import { useEffect, useState } from 'react'
import { listIngredients, createIngredient } from '../api.js'

export default function IngredientsPage() {
  const [ingredients, setIngredients] = useState([])
  const [form, setForm] = useState({ name: '', inci_name: '', price_per_kg: '' })
  const [error, setError] = useState(null)

  async function refresh() {
    try { setIngredients(await listIngredients()); setError(null) }
    catch (e) { setError(e.message) }
  }

  useEffect(() => { refresh() }, [])

  async function onSubmit(e) {
    e.preventDefault()
    if (!form.name) return
    try {
      await createIngredient({ ...form, price_per_kg: parseFloat(form.price_per_kg) || 0 })
      setForm({ name: '', inci_name: '', price_per_kg: '' })
      await refresh()
    } catch (e) { setError(e.message) }
  }

  return (
    <div>
      <h1>Справочник ингредиентов</h1>
      {error && <div className="error">{error}</div>}

      <form className="card form" onSubmit={onSubmit}>
        <div className="row">
          <input placeholder="Название (Вода)" value={form.name} onChange={e => setForm({...form, name: e.target.value})} required />
          <input placeholder="INCI (Aqua)" value={form.inci_name} onChange={e => setForm({...form, inci_name: e.target.value})} />
          <input type="number" step="0.01" placeholder="Цена за кг (₽)" value={form.price_per_kg} onChange={e => setForm({...form, price_per_kg: e.target.value})} required />
        </div>
        <button>Добавить ингредиент</button>
      </form>

      <div className="grid">
        {ingredients.map(ing => (
          <div key={ing.id} className="card">
            <div className="project-header">
              <strong>{ing.name}</strong>
              <span className="mono muted">{ing.price_per_kg} ₽/кг</span>
            </div>
            <div className="muted">{ing.inci_name || '—'}</div>
          </div>
        ))}
      </div>
    </div>
  )
}