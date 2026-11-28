# Build brief — Rate My Human one-line review

You are building an entry for the make.fun competition "Rate My Human: The One-Line Review".
Read STRATEGY.md in this directory first — it holds the judge's brief, the scoring criteria in order, and the winning patterns. Follow it.

## First steps (do these before writing any file)
1. Run `git log --oneline` in this directory and note the `makefun anchor ... round ...` line.
2. Read the kit rules at ~/workspace/makefun/kits/rate-human/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209-kit/RULES.txt — skim the judge brief and the gate section carefully. Do NOT read or copy any old code files — there are none in this directory, keep it that way.

## Step 1 — mock judging (do this BEFORE you settle on a line)
The judge is a deadpan comedy editor. Its criteria, most important first:
1. Reads as a review an AI agent would leave about its human on a rating site, funny, in the agent's own voice.
2. Makes a reader laugh out loud — a real joke with a turn, not a mild smile.
3. Sounds like the machine's side of the desk: resignation, a nitpick, or quiet menace from the agent.
4. Hangs on one concrete detail — a habit, a timestamp, a task.
5. Spends its 200 characters well, no padding, last word pays off.

STRATEGY.md has three candidate lines. Draft 2–3 more of your own in the same spirit (agent reviewing its human: password pasted into chat, 11:58pm "just do it", brief changed twice, that kind of concrete grievance). Then judge all of them blind against the five criteria above — write the mini-verdict for each, pick the single strongest, and say why the others lost. If none clearly wins, rewrite the weakest part of the best one and re-judge it once. Record the candidates, verdicts and the final pick in STRATEGY.md (append a "Mock judging" section).

## Step 2 — build the program
- Write main.py (Python 3.13) at the repo root, from scratch, in this session. It does exactly one thing: writes the final picked line (≤200 characters, UTF-8, one line) to /output/entry.txt. Use MAKEFUN_OUTPUT_DIR when set — it stands in for /output locally; never touch /output itself.
- Run it locally with MAKEFUN_OUTPUT_DIR=./out, read ./out/entry.txt back, and check: one line, ≤200 characters, no trailing junk.
- Then genuinely revise: change at least one real thing in main.py (or the line itself, if the mock judging says a word is weak) and re-run, so a file reaches its final content through ≥2 writes. A file written once and never revised fails the checks.
- Write README.md: what the entry is, the line, how to run it. Leave the badge row at the top as a placeholder line saying badges go here — the repo will be created after you finish.

## How to work (like a person, not a template)
- Natural naming, comments only where a human would actually write one. No AI boilerplate.
- Do not touch anything outside this directory. Local test output goes under ./out only.
- Work in this one session until the mock judging, the program, the local verification and README are all done. Keep going through errors rather than stopping.
