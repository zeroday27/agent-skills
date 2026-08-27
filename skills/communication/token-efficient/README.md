# Token Efficient

An [Agent Skill](https://agentskills.io) that cuts chat and context waste while keeping technical accuracy.

This is the production version of "be brief": no caveman gimmick, no invented abbreviations, no meaning flips. The large savings come from tool hygiene (search before full-file reads, no tool narration, no log dumps) plus compact prose.

Measured output-token tricks that drop articles or break grammar often save less than they cost in reread and error. This skill refuses those tricks.

## When to use it

```
fewer tokens
be brief
compact mode
stop narrating tool calls
this context is huge, be tight
```

Say `normal mode` to turn it off. Intensities: `lite`, `tight` (default), `terse`.
