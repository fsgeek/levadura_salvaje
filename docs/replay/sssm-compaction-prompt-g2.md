# Compaction prompt G.2 (mini-agent), verbatim

Source: arXiv 2611.05306v1, "You don't need long context", sections/appendix_agent_outlines.tex (the mini-agent
compaction prompt). e-print fetched 2026-12-01 from https://arxiv.org/e-print/2611.05306v1, sha256 0a0cb72a0249a0755266dd4521c89e92d7fd7e12697d0bb8a036c20f417dfa47.
Quoted for research use, with citation. The {variables} are the paper's template slots; how levadura fills them
is declared in docs/replay-design-draft-2.md.

```
Stop work. Write only a concise handoff recap; do not call tools.
The conversation will reset, and the system prompt, task, and recap will be
provided again. {persistence}

Preserve what your next stretch needs:
1. Current progress and best answer/result, separating verified facts from assumptions.
2. Relevant evidence with exact values and source locations; changes already made,
   if any, with paths and verification status.
3. What was solved, what worked, what remains unresolved, what failed, and useful commands already tried.
4. Remaining plan - outstanding subgoals, in execution order; the immediate next
   command or edit; and the condition for completion.

{handoff_details}

If important output was truncated, name a narrow command to retrieve the missing
part. Do not invent observations or repeat the full task or document manifest.
{submission_reminder}
```
