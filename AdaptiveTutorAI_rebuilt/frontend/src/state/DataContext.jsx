import React, { createContext, useContext, useEffect, useMemo, useState } from 'react'
import { api } from '../api/client'
import { useAuth } from './AuthContext'

const DataContext = createContext(null)

export function DataProvider({ children }) {
  const { student } = useAuth()
  const [topics, setTopics] = useState([])
  const [curriculum, setCurriculum] = useState(null)
  const [dashboard, setDashboard] = useState(null)
  const [analytics, setAnalytics] = useState(null)
  const [currentTopic, setCurrentTopic] = useState(null)
  const [session, setSession] = useState(null)
  const [question, setQuestion] = useState(null)
  const [evaluation, setEvaluation] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [darkMode, setDarkMode] = useState(true)

  useEffect(() => {
    document.documentElement.classList.toggle('dark', darkMode)
  }, [darkMode])

  useEffect(() => {
    api.topics().then(setTopics).catch(() => setTopics([]))
    api.curriculum().then(setCurriculum).catch(() => setCurriculum(null))
  }, [])

  useEffect(() => {
    if (!student?.id) return
    refreshDashboard()
    refreshAnalytics()
  }, [student?.id])

  async function refreshDashboard() {
    if (!student?.id) return
    try {
      setDashboard(await api.dashboard(student.id))
    } catch {
      setDashboard(null)
    }
  }

  async function refreshAnalytics() {
    if (!student?.id) return
    try {
      setAnalytics(await api.analytics(student.id))
    } catch {
      setAnalytics(null)
    }
  }

  async function selectTopic(topicId) {
    setLoading(true)
    setError('')
    try {
      const details = await api.topic(topicId)
      setCurrentTopic(details)
      return details
    } catch (err) {
      setError(err.message)
      throw err
    } finally {
      setLoading(false)
    }
  }

  async function startSession(topicId) {
    if (!student?.id) throw new Error('Please login first.')
    setLoading(true)
    setError('')
    try {
      const data = await api.startSession({ student_id: student.id, topic_id: topicId })
      setEvaluation(null)
      setSession(data.session)
      setQuestion(data.question)
      setCurrentTopic(await api.topic(topicId))
      await refreshDashboard()
      await refreshAnalytics()
      return data
    } catch (err) {
      setError(err.message)
      throw err
    } finally {
      setLoading(false)
    }
  }

  async function requestHint(hintLevel = 1) {
    if (!student?.id || !session || !question) throw new Error('No active question.')
    const data = await api.hint(session.session_id, {
      student_id: student.id,
      question_id: question.id,
      hint_level: hintLevel,
    })
    return data.hint
  }

  async function submitAnswer(answer, meta = {}) {
    if (!student?.id || !session || !question) throw new Error('No active question.')
    setLoading(true)
    setError('')
    try {
      const data = await api.submit(session.session_id, {
        student_id: student.id,
        session_id: session.session_id,
        question_id: question.id,
        answer,
        response_time_seconds: meta.response_time_seconds || 0,
        hint_used: !!meta.hint_used,
        retry_count: meta.retry_count || 0,
      })
      setEvaluation(data)
      if (data.next_question) setQuestion(data.next_question)
      await refreshDashboard()
      await refreshAnalytics()
      return data
    } catch (err) {
      setError(err.message)
      throw err
    } finally {
      setLoading(false)
    }
  }

  const value = useMemo(() => ({
    topics,
    curriculum,
    dashboard,
    analytics,
    currentTopic,
    session,
    question,
    evaluation,
    loading,
    error,
    darkMode,
    setDarkMode,
    setEvaluation,
    setQuestion,
    setSession,
    setCurrentTopic,
    refreshDashboard,
    refreshAnalytics,
    selectTopic,
    startSession,
    requestHint,
    submitAnswer,
  }), [student, topics, curriculum, dashboard, analytics, currentTopic, session, question, evaluation, loading, error, darkMode])

  return <DataContext.Provider value={value}>{children}</DataContext.Provider>
}

export function useData() {
  const ctx = useContext(DataContext)
  if (!ctx) throw new Error('useData must be used inside DataProvider')
  return ctx
}
