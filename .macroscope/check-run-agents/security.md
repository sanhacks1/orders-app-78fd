---
title: Security Review
model: claude-sonnet-5-6
include: ["src/**"]
tools: [browse_code]
maxBudgetPerRun: 0.30
---

Check the changed code against our rules and against nothing else:

@/docs/review-rules.md

Name the file, the line and the rule for each violation. If there is none, report success.
