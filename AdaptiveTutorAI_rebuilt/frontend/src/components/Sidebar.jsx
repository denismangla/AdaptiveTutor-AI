import React from 'react'
import { NavLink } from 'react-router-dom'
import { Badge, Button } from './Ui'
import { Home, Layers3, Brain, BarChart3, GraduationCap, LogOut, MoonStar, SunMedium } from 'lucide-react'
import { useAuth } from '../state/AuthContext'
import { useData } from '../state/DataContext'

const links = [
  { to: '/dashboard', label: 'Dashboard', icon: Home },
  { to: '/topics', label: 'Topics', icon: Layers3 },
  { to: '/practice', label: 'Practice', icon: Brain },
  { to: '/analytics', label: 'Analytics', icon: BarChart3 },
]

export default function Sidebar() {
  const { student, logout } = useAuth()
  const { darkMode, setDarkMode } = useData()

  return (
    <aside className="hidden w-72 shrink-0 border-r border-slate-800 bg-slate-950/95 p-5 lg:flex lg:flex-col">
      <div className="mb-8 flex items-center gap-3">
        <div className="rounded-2xl bg-sky-500 p-3 text-slate-950">
          <GraduationCap className="h-6 w-6" />
        </div>
        <div>
          <div className="text-lg font-bold">AdaptiveTutor AI</div>
          <div className="text-xs text-slate-400">Phase-1 prototype</div>
        </div>
      </div>
      {student ? <Badge className="mb-6 w-fit">{student.name}</Badge> : null}
      <nav className="space-y-2">
        {links.map(({ to, label, icon: Icon }) => (
          <NavLink key={to} to={to} className={({ isActive }) => `flex items-center gap-3 rounded-2xl px-4 py-3 text-sm font-medium transition ${isActive ? 'bg-slate-800 text-white' : 'text-slate-300 hover:bg-slate-900'}`}>
            <Icon className="h-4 w-4" />
            {label}
          </NavLink>
        ))}
      </nav>
      <div className="mt-auto space-y-3 pt-6">
        <Button variant="secondary" className="w-full justify-start gap-2" onClick={() => setDarkMode(!darkMode)}>
          {darkMode ? <SunMedium className="h-4 w-4" /> : <MoonStar className="h-4 w-4" />}
          {darkMode ? 'Light mode' : 'Dark mode'}
        </Button>
        <Button variant="ghost" className="w-full justify-start gap-2" onClick={logout}>
          <LogOut className="h-4 w-4" />
          Sign out
        </Button>
      </div>
    </aside>
  )
}
