import { useEffect, useState } from 'react'
import { listIngredients, calculateCost } from '../api.js'

export default function CalcPage() {
  const [ingredients, setIngredients] = useState([])
  const [lines, setLines] = useState([{ ingredient_id: '', percent: '' }])
  const [result, setResult] = useState(null)
  const [error, setError] = useState(null)

  useEffect(() => { listIngredients().then(setIngredients).catch(e => setError(e.message)) }, [])

  async function handleCalc() {
    try {
      const formattedLines = lines
        .filter(l => l.ingredient_id && l.percent)
        .map(l => ({ ingredient_id: parseInt(l.ingredient_id), percent: parseFloat(l.percent) }))

      if (formattedLines.length === 0) return

      const res = await calculateCost(formattedLines)
      setResult(res)
      setError(null)
    } catch (e) { setError(e.message) }
  }

  return (
    <div>
      <h1>Калькулятор себестоимости</h1>
      {error && <div className="error">{error}</div>}

      <div className="card form">
        {lines.map((line, idx) => (
          <div key={idx} className="row">
            <select
              value={line.ingredient_id}
              onChange={e => {
                const newLines = [...lines]; newLines[idx].ingredient_id = e.target.value; setLines(newLines)
              }}
              style={{ padding: '12px', borderRadius: '8px', border: '1px solid #d1d5db', flex: 2 }}
            >
              <option value="">Выбери ингредиент</option>
              {ingredients.map(i => <option key={i.id} value={i.id}>{i.name} ({i.price_per_kg} ₽/кг)</option>)}
            </select>
            <input
              type="number" step="0.1" placeholder="%"
              value={line.percent}
              onChange={e => {
                const newLines = [...lines]; newLines[idx].percent = e.target.value; setLines(newLines)
              }}
              style={{ flex: 1 }}
            />
          </div>
        ))}
        <div className="row">
          <button type="button" onClick={() => setLines([...lines, { ingredient_id: '', percent: '' }])} style={{ background: '#f3f4f6', color: '#111827' }}>+ Добавить строку</button>
          <button type="button" onClick={handleCalc}>Рассчитать</button>
        </div>
      </div>

      {result && (
        <div className="card" style={{ marginTop: '20px' }}>
          <h2>Результат: {result.material_cost} ₽</h2>
          <ul style={{ marginTop: '16px', paddingLeft: '20px' }}>
            {result.breakdown.map((b, i) => {
              const ing = ingredients.find(x => x.id === b.ingredient_id)
              return <li key={i} className="muted">{ing?.name}: {b.percent}% = {b.cost} ₽</li>
            })}
          </ul>
        </div>
      )}
    </div>
  )
}