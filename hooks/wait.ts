// Which scene Som plays, from how long nothing has changed. The watchdog asks
// every WATCH_MS, so a scene that plays once stays up for its length and one
// watch more: it holds its last frame, and is never cut short.
import type { Act } from '../types'
import { ACT_MS } from './sprite'

export const WATCH_MS = 2000
const SECOND = 1000
const MINUTE = 60 * SECOND
export const NAP_MS = 5 * MINUTE

const during = (ms: number, start: number, act: Act) =>
  ms >= start && ms < start + (ACT_MS[act] ?? 0) + WATCH_MS

// Waiting for the person: small habits in the first minute, coffee and a
// stretch by turns every 30 s after it, asleep from five minutes on.
export const waitAct = (ms: number): Act | '' => {
  if (ms >= NAP_MS) return 'sleep'
  if (ms < MINUTE) return during(ms, 20 * SECOND, 'glasses') ? 'glasses' : during(ms, 40 * SECOND, 'groom') ? 'groom' : ''
  const t = (ms - MINUTE) % MINUTE
  return during(t, 0, 'coffee') ? 'coffee' : during(t, 30 * SECOND, 'stretch') ? 'stretch' : ''
}

// One step has run for over a minute: a sip each minute, never a nap.
export const workAct = (ms: number): Act | '' =>
  ms >= MINUTE && during(ms % MINUTE, 0, 'coffee') ? 'coffee' : ''
