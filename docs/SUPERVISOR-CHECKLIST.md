# What a machine cannot check

`make check` reports on 120 mechanical properties. None of them is about
whether the thesis is any good. This page is the other list — the questions
worth a supervisor's attention, precisely because no tool will ever answer
them.

Students: read this too. Everything here is something you can check
yourself before asking anybody else to.

## The spine

- **Does the conclusion answer the question the introduction asked?**
  Read only `chapters/01-introduction.tex` and `chapters/06-conclusion.tex`,
  in that order, and nothing in between. If they do not meet, one of them
  moved during the work and was never brought back. This is the single most
  common structural fault in a thesis, and it is invisible while writing.

- **Is each research question answerable, and answered?** A question the
  study could not have falsified is a topic. A question raised in chapter 1
  and never resolved is a debt the examiner will collect.

- **Do the contributions claimed at the start survive the results?** If one
  did not, saying so is a strength. Quietly dropping it is not.

## The argument

- **Does the related work end somewhere?** A chapter that reviews without
  concluding has not earned its length. The gap should follow from the work
  reviewed rather than being asserted after it.

- **Is every design decision motivated by something other than
  convenience?** "We used a within-subjects design" is not a reason.

- **Are the limitations real ones?** A limitations section listing only
  sample size is a limitations section that has not been thought about. The
  ones that matter are usually about what the measures actually captured.

- **Is the discussion interpreting, or restating?** A discussion that walks
  through the results again in prose has skipped its job.

## The evidence

- **Does each claim in the discussion point at a specific result?** Follow
  three of them back. This is where overreach lives, and it is the thing
  examiners catch most reliably.

- **Are the statistics the right ones for the design?** No checker knows
  whether a t-test was appropriate; it only knows whether the degrees of
  freedom were reported.

- **Do the figures show what the text says they show?** Read three captions
  and look only at the figure. Axis ranges chosen to flatter a difference
  are a real and mostly unconscious habit.

- **Would somebody else get these numbers from this data?** If the analysis
  is not scripted, the answer is probably no.

## The writing

- **Can a competent person from another area follow the first two pages?**
  If not, the thesis loses its second examiner immediately.

- **Is the related work fairly represented?** Cited papers should be
  recognizable to their authors from your description of them.

- **Is anything in here not the student's own work, and unmarked?** This is
  the one item on this page with consequences beyond the grade. Mechanical
  citation checks catch a fabricated reference; they do not catch an
  unattributed paraphrase.

## Practical

- **Has the declaration been replaced with the current official wording?**
  The template ships a placeholder on purpose. It is the cheapest possible
  formal failure.

- **Do the data, materials and analysis code exist somewhere durable?** Not
  a personal cloud folder. Ask this early enough that the answer can still
  be changed.

- **Has the thesis been compiled from a clean checkout recently?** A
  document that only builds on one laptop is a document that will not build
  on submission day.

## When to run what

| When | What |
|---|---|
| Every compile | The report page from `mechcheck.sty`, automatically |
| Weekly | `make check`, and read `make progress` |
| Before each supervision meeting | `make check`, so the meeting is about the argument |
| Two weeks before submission | `make check-online` — reference verification takes time to act on |
| Submission day | `make final`, then this page |

The point of the mechanical layer is that the meeting is never spent on
it. If a supervision meeting is being used to point out an unreferenced
figure, the tooling has failed, not the student.
