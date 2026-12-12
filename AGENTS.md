# AI Discoverability

Follow [WORKING_PLAN.md](WORKING_PLAN.md) for the joint iteration with Productive UI, the agreed agent roles, the 512 MiB checkout budget and the distinction between release checks and external discovery results.

Keep the installable Skill, reference guidance, CLI and tests, and a small set of reproducible before/after case studies. Use `.work/` or `.artifacts/` for temporary browsers, source copies, and execution logs; remove them when the work ends. Do not commit controller scripts, command journals, commit/push logs, browser profiles or cache. Retain the original failure/result, reproducible inputs, and a concise final case or publication receipt. Measure the actual search rank and AI citations separately from technical fixes; preserve original observations and the user's acceptance criteria.

Run validation locally before committing. GitHub Actions is manual-only; do not dispatch it for routine development. Keep fresh benchmark output under .work and remove disposable output when finished.
