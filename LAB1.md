# Lab 1 — An Agent from Scratch

*CMSC 35370, week 1. Built in studio Monday January 4; due before class Wednesday January 6, 3:00pm. Submission is individual: you write your own agent. In studio you work in your pair — one writes, the other watches the writer's live trace and narrates it; you swap halfway.*

An agent is a loop around a model: call it, do what it asks, show it what happened, repeat until it says it's done. This week you write that loop yourself, in ~100 lines of Python, with no framework — so that nothing an agent does for the rest of the quarter is magic to you.

## The task

Build a program that takes a task string and answers it by looping a model through a calculator tool. Two on-ramps, identical deliverable — pick by taste:

- **Skeleton** (`agent_skeleton.py`): the loop with four marked holes, M1–M4. Fill them in order; each is testable alone.
- **From scratch** (`agent_from_scratch.md`): the same program specified in prose, empty file, you structure it.

Either way your agent must: call the model through the gateway, detect `ACTION:` lines, execute the calculator (restricted `eval` — empty `__builtins__`), feed results back as `OBSERVATION:` lines (errors included — error strings are how the model fixes its own calls), and stop on `FINAL:` or after 8 iterations. The stop condition is the real lesson: an agent that cannot stop is not an agent, it is a bill.

**Done when** `python smoke_test.py --lab yourfile.py` passes: your agent answers an arithmetic task it cannot do without the tool, and your trace shows the round-trip.

## Before your first run: the prediction

You know the task now; before you run anything, create `PREDICTION.md` in your lab repo with two sentences:

1. Where will your agent fail first? (Be specific: a parsing bug? the model ignoring the format? the stop condition?)
2. What will this lab cost, in tokens, across all your runs? (A number. You will be wrong; being *less* wrong each week is the skill.)

This takes two minutes and is part of every lab all quarter. Your writeup closes the loop against it.

## Rules of the game

- **Use any help you want — AI included.** Have Claude write the whole thing if you like. But you must be able to defend every line: in Wednesday's studio we will ask some of you to explain a line, or change one ("make it print each tool call") on the spot. If you can't, the lab isn't yours yet, whoever typed it.
- **No frameworks, no SDK agent helpers.** `requests` or a bare OpenAI client, a loop, a regex. The point is to see the mechanism.
- **Watch your trace while you work.** Traces appear at https://traces.agents4science.dev; the skeleton names your session `week1-` plus the last six characters of your key. Your partner's job in studio is to keep that session open and narrate what the agent is actually doing — which is routinely not what you think it's doing. Swap roles halfway.

## What to submit (by Wednesday 3:00pm)

In your course repo: the agent file, `PREDICTION.md`, and `WRITEUP.md` (≤200 words) containing:

1. What actually failed first, against your prediction.
2. What it actually cost (your budget page shows spend per session; your prediction said what?).
3. A link to one trace: your agent's first *successful* tool round-trip.

Graded on a working agent, a postmortem that matches the trace, and calibration — not on predicting well, but on measuring how you did.

## Practical notes

- No Docker this week. The week-0 Docker check is for later labs, where your agent's tools run sandboxed.
- The gateway serves four model lanes; pass `model=` to `gateway.chat` to pick one. `frontier-general` is the default; `frontier-reasoning` is a stronger commercial model; `argonne-general` and `argonne-coder` are open models served at Argonne. The reasoning lanes think before they reply, and the thinking costs output tokens — `course_kit.gateway.chat` defaults `max_tokens` to 2048 for this reason. If you use your own client and get empty replies, that's what happened.
- Your key has a hard budget cap. This lab should cost well under $0.50. If you're burning more, your loop probably isn't stopping — which is the lesson, free of charge.
- Stuck more than 10 minutes in studio: raise a hand. Floor staff also watch the fleet dashboard for stalled sessions, so asking early costs you nothing and is expected.

## Stretch (optional, ungraded)

Add a second tool — `read_file(name)`, restricted to the lab directory — and a task that needs both tools in sequence ("multiply the number in data.txt by 437"). If you do, note in your writeup what changed in your system prompt to make the model chain them. This is week 2's material arriving early.
