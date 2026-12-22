# Changelog

## 0.4.0 — 2026-12-22

- **Som moves.** The same picture, now posed frame by frame: he breathes, glances around, twitches an ear, types and slides the mouse.
- **Waiting has a story:** in the first minute he pushes his glasses up and washes his face; after it he drinks his coffee and stretches by turns; after five minutes he nods off. Your next message startles him awake.
- **A step that runs for over a minute** gets a sip of coffee each minute. He never sleeps on the job.
- The mug's handle now faces Som.
- The pane draws one picture per state (the largest about 23k characters) in place of a stack of ten layers. It is drawn as an image: the desktop's interactive frame drops PNG frames.
- Your own character still works, with the still picture and overlays as before; the scenes are Som's alone.

## 0.3.3 — 2026-11-01

- Fix: 0.3.2 drew Som as a black silhouette (a doubled quote in every colour of the picture). The build now checks each layer is well-formed SVG, and a test checks the attributes.

## 0.3.2 — 2026-11-01

- Ready for the Claude plugin directory: a listing icon (`.claude-plugin/icon.png`), a `privacyPolicyUrl`, and a Privacy section in the README (English and Thai) on what the mod reads, sends, keeps and runs.
- The debugging trace that could write a log file is gone; the mod writes no files.
- `hooks/sprite.ts` is written one SVG element per line, so it reads as the data it is.
- README images use Markdown syntax.

## 0.3.1 — 2026-11-01

- Usage-limit and Monthly-spend bars draw the used part in a clear colour (it was a dark grey that read as the empty part).
- Settings descriptions name the defaults the number fields fall back to when left empty.
- README: where the settings are in the desktop app, and that they apply to new sessions.

## 0.3.0 — 2026-11-01

- **Settings** (`userConfig`): pane language, amber/red thresholds, the cat's alarm, and which sections show. Turning Monthly spend off stops the usage endpoint being asked.
- **Thai** pane text (`language: th`).
- **New poses:** `delegate` (a paper plane while a subagent works) and an alarm layer (wide eyes, sweat drop, red !) once context passes `alarmAt` or auto-compact is due.
- **Your own character:** `tools/build_sprite.py --character <file>` reads the picture, eyes, paws and overlay offsets from a JSON file; Som's is `characters/som.json`. README has the steps.
- Demo GIF shows the new poses.

## 0.2.1 — 2026-11-01

- Percentages show at most one decimal; Monthly spend uses the account's currency symbol.
- Session cost says, on subscription plans, that it is priced at API rates and not billed.
- `tsconfig.json`, `.gitignore`, a CI check (`validate` and `test` on every push) and a Troubleshooting section in the README.

## 0.2.0 — 2026-11-01

- **Session cost:** what the session has cost so far, in US dollars.
- **Monthly spend:** this month's extra-usage spend against its cap, for accounts that have extra usage (e.g. Team or Enterprise, which have no 5-hour/7-day windows). Read from Claude's usage endpoint through Claude Code's sign-in; hidden when the account reports none.
- README (English and Thai) says which figures come from that endpoint.

## 0.1.0 — 2026-11-01

- First release: Som, a pixel office cat, in a pane beside the chat, with poses for think, read, edit, bash and done.
- Context statistics under the cat: % used, a bar by category, tokens added last turn, distance to auto-compact, and 5-hour/7-day usage limits on subscription accounts.
