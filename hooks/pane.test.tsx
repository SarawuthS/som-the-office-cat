import { expect, mock, test } from 'claude-code/testing'
import type { Act } from '../types'
import { canAct, picture } from './sprite'
import { NAP_MS, waitAct, workAct } from './wait'

const PANE = {
  plugin: 'som-the-office-cat',
  component: 'Pane',
  requestId: 'som-the-office-cat',
  props: {
    title: 'Office cat',
    isFocused: false,
    bodyColumns: 40,
    placement: 'dock',
    scroll: { offset: 0, bodyRows: 40 },
    view: {},
  },
} as const

// Shaped like a real reading (2026-11-01): tiny rows are what once printed
// as `2.5e-5%` and made the Pane refuse the whole tree.
const CONTEXT = {
  percent: 30,
  tokens: 301_641,
  window: 1_000_000,
  ms: 34,
  compactAt: 967_000,
  delta: 12_300,
  limits: [
    { kind: 'five_hour', percent: 23.5, resetsAt: '2026-11-01T08:00:00.000Z' },
    { kind: 'seven_day', percent: 88, resetsAt: '2026-11-05T02:00:00.000Z' },
  ],
  costUsd: 3.456,
  spend: { used: 12.5, limit: 100, percent: 12.4567, currency: 'USD' },
  rows: [
    { name: 'Messages', color: 'promptBorder', tokens: 217_900, kind: 'used' as const },
    { name: 'MCP tools', color: 'warning', tokens: 19_900, kind: 'used' as const },
    { name: 'MCP server instructions', color: 'inactive', tokens: 25, kind: 'used' as const },
    { name: 'Autocompact buffer', color: 'inactive', tokens: 33_000, kind: 'buffer' as const },
    { name: 'Free space', color: 'inactive', tokens: 665_400, kind: 'free' as const },
  ],
}

test('the cat and the context stats draw on every surface', async ($, on) => {
  on('state.get', (_, e) =>
    e.key === 'context' ? { value: { value: { shape: 'context-4', value: CONTEXT }, version: 1 } } : { value: { value: undefined, version: 0 } },
  )

  for (const surface of ['terminal', 'desktop', 'vscode', 'mobile'] as const) {
    const ui = await $.ui.mount({ ...PANE, surface })
    expect((await ui.find({ type: 'Text', text: /Context 30% used/ }))?.text).toContain('30%')
    expect((await ui.find({ type: 'Text', text: /301\.6k \/ 1M/ }))?.text).toContain('1M')
    expect((await ui.find({ type: 'Text', text: /last turn/ }))?.text).toContain('+12.3k')
    expect((await ui.find({ type: 'Text', text: /to auto-compact/ }))?.text).toContain('665.4k')
    expect((await ui.find({ type: 'Text', text: /7-day/ }))?.text).toContain('88%')
    expect((await ui.find({ type: 'Text', text: /^\$3\.46$/ }))?.text).toBe('$3.46')
    expect((await ui.find({ type: 'Text', text: /\/ \$100\.00/ }))?.text).toBe('$12.50 / $100.00 (12.5%)')
    expect((await ui.find({ type: 'Text', text: /at API prices/ }))?.text).toBeDefined()
    await ui.unmount()
  }
})

const seed = (value: unknown) => (_: unknown, e: { key: string }) =>
  e.key === 'context' ? { value: { value: { shape: 'context-4', value }, version: 1 } } : { value: { value: undefined, version: 0 } }

test('Thai text, and the sections settings turn off', { options: { language: 'th', showCategories: false, showMonthlySpend: false } }, async ($, on) => {
  on('state.get', seed(CONTEXT))
  for (const surface of ['terminal', 'desktop'] as const) {
    const ui = await $.ui.mount({ ...PANE, surface })
    expect((await ui.find({ type: 'Text', text: /ใช้ context ไป/ }))?.text).toBe('ใช้ context ไป 30%')
    expect((await ui.find({ type: 'Text', text: /7 วัน/ }))?.text).toContain('88%')
    expect((await ui.find({ type: 'Text', text: /ค่าใช้จ่าย session/ }))?.text).toBeDefined()
    expect(await ui.find({ type: 'Text', text: /Messages/ })).toBeUndefined()
    expect(await ui.find({ type: 'Text', text: /\$100\.00/ })).toBeUndefined()
    await ui.unmount()
  }
})

const catAlt = async (ui: { find: (q: { type: 'Svg' }) => Promise<{ props: { alt?: unknown } } | undefined> }) =>
  (await ui.find({ type: 'Svg' }))?.props.alt

test('Som sweats once context passes alarmAt', async ($, on) => {
  let percent = 90
  on('state.get', (_, e) => seed({ ...CONTEXT, percent })(_, e))
  for (const [p, alt] of [[90, 'Office cat: context nearly full'], [30, 'Office cat: idle']] as const) {
    percent = p
    const ui = await $.ui.mount({ ...PANE, surface: 'desktop' })
    expect(await catAlt(ui)).toBe(alt)
    await ui.unmount()
  }
})

test('catAlarm off keeps Som calm', { options: { catAlarm: false } }, async ($, on) => {
  on('state.get', seed({ ...CONTEXT, percent: 95 }))
  const ui = await $.ui.mount({ ...PANE, surface: 'desktop' })
  expect(await catAlt(ui)).toBe('Office cat: idle')
  await ui.unmount()
})

test('the picture is an image: the interactive frame drops the PNG frames', async ($, on) => {
  on('state.get', seed(CONTEXT))
  const ui = await $.ui.mount({ ...PANE, surface: 'desktop' })
  const svgs = await ui.findAll({ type: 'Svg' })
  expect(svgs.length).toBe(1)
  expect(svgs[0]?.props.isInteractive).toBeUndefined()
  await ui.unmount()
})

const POSES = ['idle', 'think', 'read', 'edit', 'bash', 'delegate', 'done'] as const
const ACTS = ['glasses', 'groom', 'stretch', 'coffee', 'sleep', 'wake'] as const

test('every picture is well formed and fits one Svg', () => {
  // 0.3.2 shipped fill=""#010101": every colour was lost and the cat drew black.
  const all = POSES.flatMap(p => [picture(p, '', false), picture(p, '', true), ...ACTS.map(a => picture(p, a, false))])
  for (const svg of all) {
    expect(svg).not.toMatch(/=""[^\s/>]/)
    expect(svg).toMatch(/href="data:image\/png;base64,|<path fill="#[0-9a-f]{6}"/)
    expect(svg).not.toMatch(/undefined/)
    expect(svg.length).toBeLessThan(131_073)
  }
})

test('a scene gives way to the alarm', () => {
  expect(picture('idle', 'coffee', true)).toBe(picture('idle', '', true))
})

test('the wait: habits, then coffee and stretches, then a nap', () => {
  const seen: (Act | '')[] = []
  for (let ms = 0; ms <= NAP_MS; ms += 1000) {
    const a = waitAct(ms)
    if (a !== seen[seen.length - 1]) seen.push(a)
  }
  const round = ['coffee', '', 'stretch', ''] as const
  expect(seen).toEqual(['', 'glasses', '', 'groom', '', ...round, ...round, ...round, ...round, 'sleep'])
})

test('a long run gets a sip, never a nap', () => {
  expect(workAct(59_000)).toBe('')
  expect(workAct(61_000)).toBe('coffee')
  expect(workAct(90_000)).toBe('')
  expect(workAct(9 * 60_000 + 30_000)).toBe('')
})

test('asleep after five minutes, startled awake by a message', async ($, on) => {
  const clock = mock.clock(on, { now: 1_000_000 })
  on('command.register', () => ({ value: { command: 'som-the-office-cat' } }))
  on('ui.open', () => ({ value: { isPlaced: true } }))
  on('session.start', (_, e) => ({ cwd: e.cwd }))
  on('turn.start', (_, e) => ({ turnId: e.turnId }))
  // A character without scenes waits in the still picture.
  const scene = (act: Act, otherwise: string) => `Office cat: ${canAct(act) ? act : otherwise}`
  const shown = async () => {
    const ui = await $.ui.mount({ ...PANE, surface: 'desktop' })
    const alt = await catAlt(ui)
    await ui.unmount()
    return alt
  }
  await $.session.start({ cwd: '/', surface: 'desktop', isInteractive: true })
  await clock.advance(10_000)
  expect(await shown()).toBe('Office cat: idle')
  await clock.advance(12_000)
  expect(await shown()).toBe(scene('glasses', 'idle'))
  await clock.advance(NAP_MS)
  expect(await shown()).toBe(scene('sleep', 'idle'))
  await $.turn.start({ turnId: 't1', text: 'hi' })
  expect(await shown()).toBe(scene('wake', 'think'))
  await clock.advance(6000)
  expect(await shown()).toBe('Office cat: think')
})
