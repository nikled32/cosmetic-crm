import { Routes, Route, Link } from 'react-router-dom'
import ProjectsPage from './pages/ProjectsPage.jsx'
import ProjectCard from './pages/ProjectCard.jsx'

export default function App() {
  return (
    <div className="app">
      <header>
        <Link to="/" className="logo">🧪 Cosmetic CRM</Link>
        <span className="badge">Этап 1: projects + gateway</span>
      </header>
      <main>
        <Routes>
          <Route path="/" element={<ProjectsPage />} />
          <Route path="/projects/:id" element={<ProjectCard />} />
        </Routes>
      </main>
    </div>
  )
}