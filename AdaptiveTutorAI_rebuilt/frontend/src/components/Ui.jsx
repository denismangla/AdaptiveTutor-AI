import React from 'react'
import clsx from 'clsx'

export function Card({ className = '', children }) {
  return <div className={clsx('rounded-3xl border border-slate-800 bg-slate-900/70 shadow-glow backdrop-blur', className)}>{children}</div>
}

export function Button({ className = '', variant = 'primary', children, ...props }) {
  const base = 'inline-flex items-center justify-center rounded-2xl px-4 py-2 text-sm font-semibold transition focus:outline-none focus:ring-2 focus:ring-sky-400 disabled:opacity-50'
  const styles = {
    primary: 'bg-sky-500 text-slate-950 hover:bg-sky-400',
    secondary: 'bg-slate-800 text-slate-100 hover:bg-slate-700 border border-slate-700',
    ghost: 'bg-transparent text-slate-200 hover:bg-slate-800',
  }
  return <button className={clsx(base, styles[variant], className)} {...props}>{children}</button>
}

export function Badge({ children, className = '' }) {
  return <span className={clsx('inline-flex rounded-full border border-slate-700 bg-slate-900 px-3 py-1 text-xs font-medium text-slate-200', className)}>{children}</span>
}

export function ProgressBar({ value = 0 }) {
  return (
    <div className="h-2 w-full overflow-hidden rounded-full bg-slate-800">
      <div className="h-full rounded-full bg-gradient-to-r from-sky-500 to-cyan-400 transition-all" style={{ width: `${Math.max(0, Math.min(100, value))}%` }} />
    </div>
  )
}
