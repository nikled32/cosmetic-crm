import { Routes, Route, Link } from 'react-router-dom'
import ProjectsPage from './pages/ProjectsPage.jsx'
import ProjectCard from './pages/ProjectCard.jsx'
import IngredientsPage from './pages/IngredientsPage.jsx' // <-- Новая страница
import CalcPage from './pages/CalcPage.jsx'               // <-- Новая страница

export default function App() {
  return (
    <div className="app">
      <header>
        <Link to="/" className="logo">🧪 Cosmetic CRM</Link>

        {/* Навигационное меню */}
        <nav style={{ display: 'flex', gap: '16px', marginLeft: 'auto' }}>
          <Link to="/" style={{ color: 'inherit', textDecoration: 'none', fontWeight: 500 }}>Проекты</Link>
          <Link to="/ingredients" style={{ color: 'inherit', textDecoration: 'none', fontWeight: 500 }}>Ингредиенты</Link>
          <Link to="/calc" style={{ color: 'inherit', textDecoration: 'none', fontWeight: 500 }}>Калькулятор</Link>
        </nav>
      </header>
      <main>
        <Routes>
          <Route path="/" element={<ProjectsPage />} />
          <Route path="/projects/:id" element={<ProjectCard />} />
          <Route path="/ingredients" element={<IngredientsPage />} />
          <Route path="/calc" element={<CalcPage />} />
          <Route path="*" element={<div><h1>Страница не найдена</h1><p>Проверьте адрес или вернитесь к проектам.</p><Link to="/">На главную</Link></div>} />
        </Routes>
      </main>
    </div>
  )
}