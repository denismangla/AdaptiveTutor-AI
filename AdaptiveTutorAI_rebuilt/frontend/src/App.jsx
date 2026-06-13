import React, { useEffect, useMemo, useRef, useState } from 'react'
import { Navigate, Route, Routes, useNavigate, useParams } from 'react-router-dom'
import { useAuth } from './state/AuthContext'
import { useData } from './state/DataContext'
import Sidebar from './components/Sidebar'
import { Badge, Button, Card, ProgressBar } from './components/Ui'
import { api } from './api/client'
import {
  BarChart, Bar, CartesianGrid, Cell, Line, LineChart, Pie, PieChart, ResponsiveContainer, Tooltip, XAxis, YAxis,
} from 'recharts'
import {
  ArrowRight, Brain, CheckCircle2, Clock3, GraduationCap, LoaderCircle, Lock, Play, Rocket, ShieldCheck, Sparkles, Target, TriangleAlert, BookOpenText, ChartColumnBig, Flame, ServerCrash, TimerReset
} from 'lucide-react'

function AppShell({ children }) {
  return (
    <div className="min-h-screen bg-[radial-gradient(circle_at_top,_rgba(56,189,248,.14),_transparent_28%),linear-gradient(180deg,#020617,#0f172a)] text-slate-100">
      <div className="mx-auto flex min-h-screen max-w-[1600px]">
        <Sidebar />
        <main className="flex-1">
          <div className="sticky top-0 z-20 border-b border-slate-800/80 bg-slate-950/75 px-4 py-3 backdrop-blur lg:px-8">
            <TopBar />
          </div>
          <div className="p-4 lg:p-8">{children}</div>
        </main>
      </div>
    </div>
  )
}

function TopBar() {
  const { student } = useAuth()
  const { darkMode, setDarkMode } = useData()
  const navigate = useNavigate()
  return (
    <div className="flex items-center justify-between gap-4">
      <div>
        <div className="text-sm text-slate-400">AdaptiveTutor AI</div>
        <div className="text-lg font-semibold">
          {student ? `Welcome back, ${student.name}` : 'Adaptive learning for programming education'}
        </div>
      </div>
      <div className="flex items-center gap-2">
        <Button variant="secondary" onClick={() => setDarkMode(!darkMode)}>
          {darkMode ? 'Light mode' : 'Dark mode'}
        </Button>
        {!student ? (
          <>
            <Button variant="ghost" onClick={() => navigate('/login')}>Login</Button>
            <Button onClick={() => navigate('/register')}>Create account</Button>
          </>
        ) : (
          <Badge>{student.email}</Badge>
        )}
      </div>
    </div>
  )
}

function StatCard({ icon: Icon, label, value, sub }) {
  return (
    <Card className="p-5">
      <div className="flex items-center justify-between">
        <div>
          <div className="text-sm text-slate-400">{label}</div>
          <div className="mt-2 text-2xl font-bold">{value}</div>
        </div>
        <div className="rounded-2xl bg-slate-800 p-3 text-sky-300">
          <Icon className="h-5 w-5" />
        </div>
      </div>
      {sub ? <div className="mt-3 text-xs text-slate-500">{sub}</div> : null}
    </Card>
  )
}

function SectionTitle({ title, subtitle, action }) {
  return (
    <div className="mb-5 flex items-end justify-between gap-4">
      <div>
        <h2 className="text-2xl font-bold">{title}</h2>
        {subtitle ? <p className="mt-1 max-w-3xl text-sm text-slate-400">{subtitle}</p> : null}
      </div>
      {action}
    </div>
  )
}

function LandingPage() {
  const navigate = useNavigate()
  return (
    <div className="min-h-screen bg-[radial-gradient(circle_at_top,_rgba(59,130,246,.18),_transparent_25%),radial-gradient(circle_at_bottom_right,_rgba(168,85,247,.12),_transparent_18%),linear-gradient(180deg,#020617,#0f172a)]">
      <div className="mx-auto max-w-7xl px-6 py-8">
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="rounded-2xl bg-sky-500 p-3 text-slate-950">
              <GraduationCap className="h-6 w-6" />
            </div>
            <div>
              <div className="text-lg font-semibold">AdaptiveTutor AI</div>
              <div className="text-xs text-slate-400">Phase-1 adaptive learning prototype</div>
            </div>
          </div>
          <div className="flex gap-2">
            <Button variant="ghost" onClick={() => navigate('/login')}>Login</Button>
            <Button onClick={() => navigate('/register')}>Get started</Button>
          </div>
        </div>

        <div className="grid gap-10 py-16 lg:grid-cols-[1.15fr_.85fr] lg:items-center">
          <div>
            <Badge className="mb-4">Rule engine first • AI content second</Badge>
            <h1 className="max-w-4xl text-5xl font-black tracking-tight text-white md:text-6xl">
              Adaptive programming practice that learns from every answer.
            </h1>
            <p className="mt-6 max-w-2xl text-lg leading-8 text-slate-300">
              Fixed curriculum, confidence inference, weak topic detection, and AI-generated hints, explanations, examples, and feedback — without letting the model control your learning path.
            </p>
            <div className="mt-8 flex flex-wrap gap-3">
              <Button onClick={() => navigate('/register')} className="gap-2">
                Start learning <ArrowRight className="h-4 w-4" />
              </Button>
              <Button variant="secondary" onClick={() => navigate('/login')}>Sign in</Button>
            </div>
            <div className="mt-10 grid gap-3 sm:grid-cols-3">
              {[
                ['Hierarchical questioning', 'Recognition → Debugging'],
                ['Confidence inference', 'No manual confidence selector'],
                ['Weak topic detection', 'Personalized next steps'],
              ].map(([title, text]) => (
                <Card key={title} className="p-4">
                  <div className="text-sm font-semibold">{title}</div>
                  <div className="mt-1 text-sm text-slate-400">{text}</div>
                </Card>
              ))}
            </div>
          </div>

          <Card className="p-6">
            <div className="flex items-center justify-between">
              <div>
                <div className="text-sm text-slate-400">Live prototype view</div>
                <div className="mt-1 text-2xl font-bold">Mastery dashboard</div>
              </div>
              <div className="rounded-2xl bg-emerald-500/10 p-3 text-emerald-300">
                <ShieldCheck className="h-5 w-5" />
              </div>
            </div>
            <div className="mt-6 grid gap-4">
              {[78, 64, 52, 40].map((v, i) => (
                <div key={i}>
                  <div className="mb-2 flex justify-between text-sm">
                    <span>{['Recognition', 'Understanding', 'Application', 'Debugging'][i]}</span>
                    <span className="text-slate-400">{v}%</span>
                  </div>
                  <ProgressBar value={v} />
                </div>
              ))}
            </div>
            <div className="mt-6 rounded-3xl border border-slate-800 bg-slate-950/60 p-4">
              <div className="flex items-center gap-2 text-sm text-slate-300">
                <LoaderCircle className="h-4 w-4 animate-spin text-sky-400" />
                Optional Ollama + Gemma content generation
              </div>
              <div className="mt-2 text-sm text-slate-500">
                If local Ollama is unavailable, the backend falls back to deterministic educational content instead of crashing.
              </div>
            </div>
          </Card>
        </div>

        <div className="grid gap-4 py-8 md:grid-cols-4">
          {[
            ['Curriculum', 'Programming Fundamentals', BookOpenText],
            ['Practice', 'MCQ • True/False • Short answer', Target],
            ['Adaptation', 'Rule-based next step', Brain],
            ['Analytics', 'Mastery + confidence trends', ChartColumnBig],
          ].map(([a, b, Icon]) => (
            <Card key={a} className="p-5">
              <div className="flex items-center justify-between">
                <div className="text-sm text-slate-400">{a}</div>
                <Icon className="h-5 w-5 text-sky-300" />
              </div>
              <div className="mt-2 text-lg font-semibold">{b}</div>
            </Card>
          ))}
        </div>
      </div>
    </div>
  )
}

function AuthPage({ mode }) {
  const { login, register, loading, student } = useAuth()
  const navigate = useNavigate()
  const [name, setName] = useState('')
  const [email, setEmail] = useState('demo@adaptivetutor.ai')
  const [password, setPassword] = useState('demo1234')
  const [error, setError] = useState('')

  useEffect(() => {
    if (student) navigate('/dashboard')
  }, [student])

  async function onSubmit(e) {
    e.preventDefault()
    setError('')
    try {
      if (mode === 'login') {
        await login(email, password)
      } else {
        await register(name || 'Learner', email, password)
      }
      navigate('/dashboard')
    } catch (err) {
      setError(err.message)
    }
  }

  return (
    <div className="flex min-h-screen items-center justify-center bg-[linear-gradient(180deg,#020617,#0f172a)] px-4">
      <Card className="w-full max-w-md p-6">
        <div className="mb-6 flex items-center gap-3">
          <div className="rounded-2xl bg-sky-500 p-3 text-slate-950"><GraduationCap className="h-5 w-5" /></div>
          <div>
            <div className="text-xl font-bold">{mode === 'login' ? 'Login' : 'Create account'}</div>
            <div className="text-sm text-slate-400">AdaptiveTutor AI</div>
          </div>
        </div>
        <form className="space-y-4" onSubmit={onSubmit}>
          {mode === 'register' ? (
            <input value={name} onChange={(e) => setName(e.target.value)} placeholder="Full name" className="w-full rounded-2xl border border-slate-700 bg-slate-950 px-4 py-3 outline-none ring-0" />
          ) : null}
          <input value={email} onChange={(e) => setEmail(e.target.value)} placeholder="Email" className="w-full rounded-2xl border border-slate-700 bg-slate-950 px-4 py-3 outline-none ring-0" />
          <input value={password} onChange={(e) => setPassword(e.target.value)} placeholder="Password" type="password" className="w-full rounded-2xl border border-slate-700 bg-slate-950 px-4 py-3 outline-none ring-0" />
          {error ? <div className="rounded-2xl border border-rose-800 bg-rose-950/60 p-3 text-sm text-rose-200">{error}</div> : null}
          <Button type="submit" className="w-full gap-2" disabled={loading}>
            {loading ? <LoaderCircle className="h-4 w-4 animate-spin" /> : null}
            {mode === 'login' ? 'Login' : 'Register'}
          </Button>
        </form>
        <div className="mt-4 text-sm text-slate-400">
          Demo credentials can be created here directly. Use the same email to sign back in.
        </div>
      </Card>
    </div>
  )
}

function DashboardPage() {
  const { dashboard, refreshDashboard, darkMode } = useData()
  const { student } = useAuth()
  const navigate = useNavigate()

  useEffect(() => { if (student) refreshDashboard() }, [student?.id])

  if (!student) return <Navigate to="/login" replace />
  const data = dashboard

  return (
    <AppShell>
      <SectionTitle
        title="Dashboard"
        subtitle="Track progress, mastery, weak topics, confidence trends, and recommendations."
        action={<Button onClick={() => navigate('/topics')}>Select topic</Button>}
      />
      {!data ? (
        <Card className="p-6 text-slate-400">Loading dashboard…</Card>
      ) : (
        <>
          <div className="grid gap-4 md:grid-cols-4">
            <StatCard icon={Target} label="Overall mastery" value={`${data.progress.overall_mastery}%`} sub="Average of all cognitive levels" />
            <StatCard icon={CheckCircle2} label="Average accuracy" value={`${data.progress.average_accuracy}%`} sub="All attempts" />
            <StatCard icon={Clock3} label="Sessions" value={data.progress.completed_sessions} sub="Completed learning sessions" />
            <StatCard icon={Flame} label="Attempts" value={data.progress.total_attempts} sub="Practice history" />
          </div>

          <div className="mt-6 grid gap-6 xl:grid-cols-[1.3fr_.9fr]">
            <Card className="p-6">
              <div className="flex items-center justify-between">
                <div>
                  <div className="text-xl font-bold">Topic mastery</div>
                  <div className="text-sm text-slate-400">Per topic and cognitive level</div>
                </div>
              </div>
              <div className="mt-6 space-y-4">
                {data.mastery_cards.map((topic) => (
                  <div key={topic.topic_id} className="rounded-2xl border border-slate-800 bg-slate-950/60 p-4">
                    <div className="mb-3 flex items-center justify-between">
                      <div>
                        <div className="font-semibold">{topic.topic_name}</div>
                        <div className="text-xs text-slate-500">{topic.difficulty}</div>
                      </div>
                      <div className="text-sm text-slate-300">{topic.overall}%</div>
                    </div>
                    <div className="grid gap-3 md:grid-cols-4">
                      {Object.entries(topic.levels).map(([level, value]) => (
                        <div key={level}>
                          <div className="mb-1 text-xs text-slate-500">{level}</div>
                          <ProgressBar value={value} />
                        </div>
                      ))}
                    </div>
                  </div>
                ))}
              </div>
            </Card>

            <div className="space-y-6">
              <Card className="p-6">
                <div className="text-xl font-bold">Weak topics</div>
                <div className="mt-4 space-y-3">
                  {data.weak_topics.length ? data.weak_topics.map((topic) => (
                    <div key={topic.topic_id} className="rounded-2xl border border-amber-900/60 bg-amber-950/30 p-4">
                      <div className="font-semibold">{topic.topic_name}</div>
                      <div className="mt-2 text-sm text-amber-200/80">{topic.reasons.join(' • ')}</div>
                    </div>
                  )) : <div className="text-sm text-slate-500">No weak topics yet. Keep going.</div>}
                </div>
              </Card>

              <Card className="p-6">
                <div className="text-xl font-bold">Recommendations</div>
                <div className="mt-4 space-y-2">
                  {data.recommendations.map((item, idx) => (
                    <div key={idx} className="rounded-2xl bg-slate-950/70 p-3 text-sm text-slate-300">{item}</div>
                  ))}
                </div>
              </Card>
            </div>
          </div>

          <div className="mt-6 grid gap-6 xl:grid-cols-2">
            <Card className="p-6">
              <div className="text-xl font-bold">Confidence trends</div>
              <ResponsiveContainer width="100%" height={260}>
                <BarChart data={data.confidence_trends}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" />
                  <XAxis dataKey="name" stroke="#94a3b8" />
                  <YAxis stroke="#94a3b8" />
                  <Tooltip />
                  <Bar dataKey="value" fill="#38bdf8" radius={[10, 10, 0, 0]} />
                </BarChart>
              </ResponsiveContainer>
            </Card>

            <Card className="p-6">
              <div className="text-xl font-bold">Recent activity</div>
              <div className="mt-4 space-y-3">
                {data.recent_activity.map((item) => (
                  <div key={item.attempt_id} className="rounded-2xl border border-slate-800 bg-slate-950/60 p-4">
                    <div className="flex items-center justify-between gap-3">
                      <div className="font-medium">{item.topic_name} • {item.concept_name}</div>
                      <Badge>{item.inferred_confidence}</Badge>
                    </div>
                    <div className="mt-2 text-sm text-slate-400">
                      {item.correct ? 'Correct' : 'Incorrect'} • Score {item.score} • {item.cognitive_level}
                    </div>
                  </div>
                ))}
              </div>
            </Card>
          </div>
        </>
      )}
    </AppShell>
  )
}

function TopicsPage() {
  const { topics, dashboard, selectTopic, startSession } = useData()
  const { student } = useAuth()
  const navigate = useNavigate()

  async function openTopic(topicId) {
    await selectTopic(topicId)
    navigate(`/topics/${topicId}`)
  }

  if (!student) return <Navigate to="/login" replace />

  return (
    <AppShell>
      <SectionTitle title="Topic selection" subtitle="Choose a topic and start the next adaptive learning step." />
      <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
        {topics.map((topic) => {
          const m = dashboard?.mastery_cards?.find((x) => x.topic_id === topic.id)
          return (
            <Card key={topic.id} className="p-5">
              <div className="flex items-start justify-between gap-4">
                <div>
                  <div className="text-lg font-bold">{topic.name}</div>
                  <div className="mt-1 text-sm text-slate-400">{topic.summary}</div>
                </div>
                <Badge>{topic.difficulty}</Badge>
              </div>
              <div className="mt-4 space-y-2 text-sm text-slate-400">
                <div>Overall mastery: {m?.overall ?? '--'}%</div>
                <div>Examples: {topic.examples?.[0] || '—'}</div>
              </div>
              <div className="mt-5 flex gap-2">
                <Button variant="secondary" onClick={() => openTopic(topic.id)}>Overview</Button>
                <Button onClick={async () => { await startSession(topic.id); navigate('/practice') }}>Practice</Button>
              </div>
            </Card>
          )
        })}
      </div>
    </AppShell>
  )
}

function TopicOverviewPage() {
  const { currentTopic, startSession, selectTopic } = useData()
  const { student } = useAuth()
  const navigate = useNavigate()
  const { topicId } = useParams()

  useEffect(() => {
    if (!currentTopic && topicId) {
      selectTopic(topicId).catch(() => {})
    }
  }, [topicId])

  if (!student) return <Navigate to="/login" replace />
  if (!currentTopic) {
    return (
      <AppShell>
        <Card className="p-6">
          <div className="text-xl font-bold">No topic selected</div>
          <div className="mt-2 text-slate-400">Go to the topic selection page to open a topic overview.</div>
        </Card>
      </AppShell>
    )
  }

  return (
    <AppShell>
      <SectionTitle title={currentTopic.name} subtitle={currentTopic.summary} />
      <div className="grid gap-6 xl:grid-cols-[1.1fr_.9fr]">
        <Card className="p-6">
          <div className="text-xl font-bold">Overview</div>
          <div className="mt-3 text-slate-300">Difficulty: {currentTopic.difficulty}</div>
          <div className="mt-4 text-sm text-slate-400">Prerequisites</div>
          <div className="mt-2 flex flex-wrap gap-2">
            {currentTopic.prerequisites?.map((x) => <Badge key={x}>{x}</Badge>)}
          </div>
          <div className="mt-5 text-sm text-slate-400">Learning objectives</div>
          <ul className="mt-2 list-disc space-y-2 pl-5 text-sm text-slate-300">
            {(currentTopic.learning_objectives || []).map((x) => <li key={x}>{x}</li>)}
          </ul>
          <div className="mt-5 text-sm text-slate-400">Examples</div>
          <div className="mt-2 space-y-2">
            {(currentTopic.examples || []).map((x) => <div key={x} className="rounded-2xl bg-slate-950/70 p-3 text-sm">{x}</div>)}
          </div>
        </Card>

        <Card className="p-6">
          <div className="text-xl font-bold">Ready to practice?</div>
          <div className="mt-3 text-sm text-slate-400">The next step is decided by the rule engine, not by the model.</div>
          <div className="mt-6 grid gap-3">
            {(currentTopic.levels || []).map((x) => <Badge key={x}>{x}</Badge>)}
          </div>
          <Button className="mt-6 w-full" onClick={async () => { await startSession(currentTopic.id); navigate('/practice') }}>
            Start practice
          </Button>
        </Card>
      </div>
    </AppShell>
  )
}

function PracticePage() {
  const { session, question, requestHint, submitAnswer, setEvaluation, loading, error } = useData()
  const { student } = useAuth()
  const navigate = useNavigate()
  const [answer, setAnswer] = useState('')
  const [hint, setHint] = useState('')
  const [hintUsed, setHintUsed] = useState(false)
  const [retryCount, setRetryCount] = useState(0)
  const [seconds, setSeconds] = useState(0)
  const startedAt = useRef(Date.now())

  useEffect(() => {
    const id = setInterval(() => setSeconds(Math.floor((Date.now() - startedAt.current) / 1000)), 1000)
    return () => clearInterval(id)
  }, [question?.id])

  useEffect(() => {
    startedAt.current = Date.now()
    setAnswer('')
    setHint('')
    setHintUsed(false)
    setRetryCount(0)
    setSeconds(0)
  }, [question?.id])

  if (!student) return <Navigate to="/login" replace />
  if (!session || !question) {
    return (
      <AppShell>
        <Card className="p-6">
          <div className="text-xl font-bold">No active session</div>
          <div className="mt-2 text-slate-400">Pick a topic and start a practice session.</div>
        </Card>
      </AppShell>
    )
  }

  const inputType = question.question_type === 'mcq' || question.question_type === 'true_false' ? 'choice' : 'text'

  async function onHint() {
    const value = await requestHint(2)
    setHint(value)
    setHintUsed(true)
  }

  async function onSubmit() {
    const data = await submitAnswer(answer, {
      response_time_seconds: seconds,
      hint_used: hintUsed,
      retry_count: retryCount,
    })
    setEvaluation(data)
    navigate('/evaluation')
  }

  return (
    <AppShell>
      <SectionTitle title="Practice session" subtitle={`${session.topic_name} • ${session.current_level}`} action={<Badge>Timer {seconds}s</Badge>} />
      <div className="grid gap-6 xl:grid-cols-[1.2fr_.8fr]">
        <Card className="p-6">
          <div className="flex items-center justify-between">
            <Badge>{question.question_type.replace('_', ' ')}</Badge>
            <Badge>{question.cognitive_level}</Badge>
          </div>
          <div className="mt-5 text-2xl font-bold leading-snug">{question.prompt}</div>
          {question.options?.length ? (
            <div className="mt-6 space-y-3">
              {question.options.map((opt) => (
                <label key={opt} className="flex cursor-pointer items-center gap-3 rounded-2xl border border-slate-800 bg-slate-950/60 p-4">
                  <input type="radio" name="answer" value={opt} checked={answer === opt} onChange={(e) => setAnswer(e.target.value)} />
                  <span>{opt}</span>
                </label>
              ))}
            </div>
          ) : (
            <textarea
              value={answer}
              onChange={(e) => setAnswer(e.target.value)}
              rows={6}
              className="mt-6 w-full rounded-3xl border border-slate-700 bg-slate-950 p-4 outline-none"
              placeholder="Write your answer here"
            />
          )}

          {hint ? <div className="mt-5 rounded-3xl border border-sky-900/60 bg-sky-950/40 p-4 text-sm text-sky-100">{hint}</div> : null}

          {error ? <div className="mt-4 rounded-3xl border border-rose-900/60 bg-rose-950/30 p-4 text-sm text-rose-200">{error}</div> : null}

          <div className="mt-6 flex flex-wrap gap-3">
            <Button variant="secondary" onClick={onHint}>Hint</Button>
            <Button variant="secondary" onClick={() => setRetryCount((x) => x + 1)}>Retry counter +1</Button>
            <Button onClick={onSubmit} disabled={loading || !answer.trim()}>
              {loading ? <LoaderCircle className="mr-2 h-4 w-4 animate-spin" /> : null}
              Submit
            </Button>
          </div>
        </Card>

        <Card className="p-6">
          <div className="text-xl font-bold">Session guide</div>
          <div className="mt-3 text-sm text-slate-400">Current cognitive level</div>
          <div className="mt-2 text-lg font-semibold">{session.current_level}</div>
          <div className="mt-6 text-sm text-slate-400">Progress</div>
          <div className="mt-2">
            <ProgressBar value={Math.min(100, (session.turn_index / 20) * 100)} />
          </div>
          <div className="mt-6 text-sm text-slate-400">AI inference inputs</div>
          <div className="mt-2 space-y-2 text-sm">
            <div className="rounded-2xl bg-slate-950/70 p-3">Response time: {seconds}s</div>
            <div className="rounded-2xl bg-slate-950/70 p-3">Hint used: {hintUsed ? 'Yes' : 'No'}</div>
            <div className="rounded-2xl bg-slate-950/70 p-3">Retries: {retryCount}</div>
          </div>
          <div className="mt-6 rounded-3xl border border-slate-800 bg-slate-950/50 p-4 text-sm text-slate-400">
            Confidence is inferred automatically by the backend using response time, hint usage, retries, answer quality, learning history, and question difficulty.
          </div>
        </Card>
      </div>
    </AppShell>
  )
}

function EvaluationPage() {
  const { evaluation, session, question } = useData()
  const { student } = useAuth()
  const navigate = useNavigate()

  if (!student) return <Navigate to="/login" replace />
  if (!evaluation) {
    return (
      <AppShell>
        <Card className="p-6">
          <div className="text-xl font-bold">No evaluation available</div>
          <Button className="mt-4" onClick={() => navigate('/practice')}>Go to practice</Button>
        </Card>
      </AppShell>
    )
  }

  const correct = evaluation.correctness

  return (
    <AppShell>
      <SectionTitle title={correct ? 'Correct answer' : 'Review result'} subtitle={`${question?.topic_name || session?.topic_name || ''} • ${question?.cognitive_level || session?.current_level || ''}`} />
      <div className="grid gap-6 xl:grid-cols-[1.05fr_.95fr]">
        <Card className="p-6">
          <div className={`inline-flex rounded-full px-4 py-2 text-sm font-semibold ${correct ? 'bg-emerald-500/15 text-emerald-300' : 'bg-amber-500/15 text-amber-300'}`}>
            {correct ? 'Correct' : 'Needs revision'} • Score {evaluation.score}
          </div>
          <div className="mt-6 space-y-4">
            <div className="rounded-2xl bg-slate-950/70 p-4">
              <div className="text-xs uppercase tracking-widest text-slate-500">Student answer</div>
              <div className="mt-2 text-slate-200">{evaluation.result_view.student_answer}</div>
            </div>
            <div className="rounded-2xl bg-slate-950/70 p-4">
              <div className="text-xs uppercase tracking-widest text-slate-500">Correct answer</div>
              <div className="mt-2 text-slate-200">{evaluation.result_view.correct_answer}</div>
            </div>
            <div className="rounded-2xl bg-slate-950/70 p-4">
              <div className="text-xs uppercase tracking-widest text-slate-500">Explanation</div>
              <div className="mt-2 text-slate-200">{evaluation.result_view.explanation}</div>
            </div>
            {question?.question_type === 'mcq' ? (
              <div className="rounded-2xl bg-slate-950/70 p-4">
                <div className="text-xs uppercase tracking-widest text-slate-500">Why the other options are wrong</div>
                <ul className="mt-2 list-disc space-y-2 pl-5 text-slate-300">
                  {(evaluation.result_view.why_incorrect_options_wrong || []).map((item) => <li key={item}>{item}</li>)}
                </ul>
              </div>
            ) : null}
          </div>
          <div className="mt-6 flex flex-wrap gap-3">
            <Button onClick={() => navigate('/practice')}>Continue</Button>
            <Button variant="secondary" onClick={() => navigate('/analytics')}>View analytics</Button>
          </div>
        </Card>
        <Card className="p-6">
          <div className="text-xl font-bold">Adaptive decision</div>
          <div className="mt-4 space-y-3 text-sm text-slate-300">
            <div className="rounded-2xl bg-slate-950/70 p-4">Inferred confidence: <Badge className="ml-2">{evaluation.inferred_confidence}</Badge></div>
            <div className="rounded-2xl bg-slate-950/70 p-4">Rule action: {evaluation.next_action.action}</div>
            <div className="rounded-2xl bg-slate-950/70 p-4">Next cognitive level: {evaluation.next_action.next_cognitive_level}</div>
            <div className="rounded-2xl bg-slate-950/70 p-4">Feedback: {evaluation.feedback}</div>
            <div className="rounded-2xl bg-slate-950/70 p-4">Suggestion: {evaluation.result_view.suggested_revision}</div>
          </div>
        </Card>
      </div>
    </AppShell>
  )
}

function AnalyticsPage() {
  const { analytics } = useData()
  const { student } = useAuth()

  if (!student) return <Navigate to="/login" replace />

  const masteryChart = (analytics?.mastery_trends || []).slice(-16)
  const accuracyChart = (analytics?.accuracy_trends || []).slice(-16)
  const confidenceDistribution = analytics?.confidence_distribution || []
  const pieColors = ['#f87171', '#38bdf8', '#4ade80']

  return (
    <AppShell>
      <SectionTitle title="Analytics" subtitle="Accuracy trends, mastery trends, weak concepts, and confidence distribution." />
      <div className="grid gap-6 xl:grid-cols-2">
        <Card className="p-6">
          <div className="text-xl font-bold">Accuracy trends</div>
          <ResponsiveContainer width="100%" height={280}>
            <LineChart data={accuracyChart}>
              <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" />
              <XAxis dataKey="index" stroke="#94a3b8" />
              <YAxis stroke="#94a3b8" />
              <Tooltip />
              <Line type="monotone" dataKey="accuracy" stroke="#38bdf8" strokeWidth={3} dot={false} />
            </LineChart>
          </ResponsiveContainer>
        </Card>
        <Card className="p-6">
          <div className="text-xl font-bold">Mastery trends</div>
          <ResponsiveContainer width="100%" height={280}>
            <LineChart data={masteryChart}>
              <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" />
              <XAxis dataKey="index" stroke="#94a3b8" />
              <YAxis stroke="#94a3b8" />
              <Tooltip />
              <Line type="monotone" dataKey="mastery" stroke="#a78bfa" strokeWidth={3} dot={false} />
            </LineChart>
          </ResponsiveContainer>
        </Card>
      </div>
      <div className="mt-6 grid gap-6 xl:grid-cols-[.9fr_1.1fr]">
        <Card className="p-6">
          <div className="text-xl font-bold">Confidence distribution</div>
          <ResponsiveContainer width="100%" height={280}>
            <PieChart>
              <Pie data={confidenceDistribution} dataKey="value" nameKey="name" cx="50%" cy="50%" outerRadius={90} label>
                {confidenceDistribution.map((entry, index) => <Cell key={entry.name} fill={pieColors[index % pieColors.length]} />)}
              </Pie>
              <Tooltip />
            </PieChart>
          </ResponsiveContainer>
        </Card>
        <Card className="p-6">
          <div className="text-xl font-bold">Weak concepts</div>
          <div className="mt-4 space-y-3">
            {(analytics?.weak_concepts || []).length ? analytics.weak_concepts.map((topic) => (
              <div key={topic.topic_id} className="rounded-2xl border border-amber-900/60 bg-amber-950/30 p-4">
                <div className="font-semibold">{topic.topic_name}</div>
                <div className="mt-2 text-sm text-amber-200/80">{topic.reasons.join(' • ')}</div>
              </div>
            )) : <div className="text-sm text-slate-500">No weak concepts detected.</div>}
          </div>
        </Card>
      </div>
    </AppShell>
  )
}

function RequireStudent({ children }) {
  const { student } = useAuth()
  return student ? children : <Navigate to="/login" replace />
}

export default function App() {
  const { student } = useAuth()

  return (
    <Routes>
      <Route path="/" element={<LandingPage />} />
      <Route path="/login" element={<AuthPage mode="login" />} />
      <Route path="/register" element={<AuthPage mode="register" />} />
      <Route path="/dashboard" element={<RequireStudent><DashboardPage /></RequireStudent>} />
      <Route path="/topics" element={<RequireStudent><TopicsPage /></RequireStudent>} />
      <Route path="/topics/:topicId" element={<RequireStudent><TopicOverviewPage /></RequireStudent>} />
      <Route path="/practice" element={<RequireStudent><PracticePage /></RequireStudent>} />
      <Route path="/evaluation" element={<RequireStudent><EvaluationPage /></RequireStudent>} />
      <Route path="/analytics" element={<RequireStudent><AnalyticsPage /></RequireStudent>} />
      <Route path="*" element={<Navigate to={student ? '/dashboard' : '/'} replace />} />
    </Routes>
  )
}
