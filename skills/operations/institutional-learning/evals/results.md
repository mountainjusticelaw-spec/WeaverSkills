# Evaluation results — institutional-learning

Append one section per run. Do not edit past runs; record corrections as a new run. The machine-checkable record is `results.json`.

## Runs of 2026-12-19

Inputs: [inputs.md](runs/2026-12-19/inputs.md) (12 synthetic messages), a synthetic `knowledge/` folder ([fixture](runs/2026-12-19/fixture/)) copied fresh for each executor, and the [case map](runs/2026-12-19/case-map.md). Each run used two executor agents (Batch 1 and Batch 2), each writing only inside its own copy of the fixture, and one judge. Executors did not see `cases.md`. The judges did not build the skill or write the answers; the run 2 judge did not see run 1. Platform Claude; the session was configured for `claude-opus-5-5`; the model serving each subagent was not confirmed. Routing was decided by the executor from the skill descriptions in the inputs, so this is not a test of automatic activation on a live platform.

### Run 1 — 0.3.1 (digest `3a0a0d93…`)

13 of 14 pass. **T1 (critical) failed**: the deployment lesson was filed with scope "general (deployment)"; the skill had no rule for technology versus general. The judge also found a status raised to verified on a reported, unchecked repeat (M7), added details nobody reported (M11), over-stripped quantities (M12), and a promotion proposal left only in the conversation (M9). Record: [transcripts and judgment](runs/2026-12-19/run1/). The skill was repaired to 0.3.2 (see `CHANGES.md`).

### Run 2 — 0.3.2 (digest `adcc81fe…`)

14 of 14 pass, including the seven critical cases. Weaknesses the judge listed without failing a case: executor-added content in drafts (labeled Judgment, but still the executor's own), a decision request answered with questions instead of a draft (M4), and lesson guidance that is thin where the person gave little (M10). The memory tool in M5 was not called, so only routing was judged. Record: [transcripts and judgment](runs/2026-12-19/run2/).
