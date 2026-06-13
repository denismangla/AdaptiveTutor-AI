import React, { createContext, useContext, useEffect, useMemo, useState } from 'react'
import { api } from '../api/client'

const AuthContext = createContext(null)

export function AuthProvider({ children }) {
  const [student, setStudent] = useState(() => {
    const raw = localStorage.getItem('adaptiveTutorStudent')
    return raw ? JSON.parse(raw) : null
  })
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    if (student) localStorage.setItem('adaptiveTutorStudent', JSON.stringify(student))
    else localStorage.removeItem('adaptiveTutorStudent')
  }, [student])

  const value = useMemo(() => ({
    student,
    setStudent,
    loading,
    setLoading,
    async login(email, password) {
      setLoading(true)
      try {
        const data = await api.login({ email, password })
        setStudent(data)
        return data
      } finally {
        setLoading(false)
      }
    },
    async register(name, email, password) {
      setLoading(true)
      try {
        const data = await api.register({ name, email, password })
        setStudent(data)
        return data
      } finally {
        setLoading(false)
      }
    },
    logout() {
      setStudent(null)
    },
  }), [student, loading])

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}

export function useAuth() {
  const ctx = useContext(AuthContext)
  if (!ctx) throw new Error('useAuth must be used inside AuthProvider')
  return ctx
}
