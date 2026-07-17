import { BrowserRouter, Routes, Route, NavLink } from 'react-router-dom'
import BattlePage from './pages/BattlePage'
import LeaderboardPage from './pages/LeaderboardPage'

export default function App() {
  return (
    <BrowserRouter>
      <div className="min-h-screen bg-gray-950 text-white">
        <nav className="border-b border-gray-800 px-6 py-4 flex gap-6 items-center">
          <span className="font-bold text-lg tracking-tight">🎬 Movie Battle</span>
          <NavLink
            to="/"
            end
            className={({ isActive }) =>
              isActive ? 'text-indigo-400 font-medium' : 'text-gray-400 hover:text-white transition-colors'
            }
          >
            Battle
          </NavLink>
          <NavLink
            to="/leaderboard"
            className={({ isActive }) =>
              isActive ? 'text-indigo-400 font-medium' : 'text-gray-400 hover:text-white transition-colors'
            }
          >
            Leaderboard
          </NavLink>
        </nav>

        <main className="max-w-5xl mx-auto px-4 py-8">
          <Routes>
            <Route path="/" element={<BattlePage />} />
            <Route path="/leaderboard" element={<LeaderboardPage />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  )
}
