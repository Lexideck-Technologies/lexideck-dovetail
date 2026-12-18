# Steer-1: SPARK axis diagnosis and levers

## Contents

Read this first, then grep the one block you need. Each axis block opens with a
`## ` heading that starts with the axis letter.

- S: Skills
- P: Personalities, including the un-tool lever (ask the user)
- A: Approaches
- R: Resources
- K: Knowledge
- Confusable pairs: a pointer to `SKILL.md`
- Uncovered

Each axis block gives the self-observable signature of a deficit on that axis,
then the highest-leverage-per-cost levers that move it, with their cost.

## S — Skills

**Signature:** the obvious tool runs, returns a correct-shaped result, and
nothing errored or was denied — but the output is shallow, generic, or wrong
in a way that re-running the same call won't fix. Nothing is missing or
blocked; the ceiling on what this configuration can *do* is just low.

| Lever | Corpus primitive | Cost |
|---|---|---|
| Raise the pinned model tier (optionally `[1m]` context) for the whole session | `Model_Selection_Setting` | one `settings.json` key edit |
| Pin just one spawned subagent to a stronger model, without changing the session default | `Agent_Model_Override_Param` | one `Agent()` call parameter |
| Spawn under a different named persona to inherit its bundled tool-allowlist / ability profile (Explore vs Plan vs general-purpose) | `Agent_Subagent_Type_Persona_Enum` | choice of `subagent_type`, no install |
| Flip an already-installed plugin's `enabledPlugins` key on to gain its whole commands+agents+hooks+tools bundle at once | `Enabled_Plugins_Toggle` | one boolean in `settings.json` |
| Author, test, grade, and package a brand-new skill when nothing existing covers the gap | `skill-creator (skill-creator:skill-creator)` | expensive: a full build-test-grade subagent loop — use only when the four cheap levers above genuinely don't reach |

## P — Personalities

**Signature:** the friction is about *who decides and when they're told*, not
about what's possible or known. The session notices it is interrupting for
things the user didn't need to weigh in on, or conversely is guessing through
a decision the user actually wanted asked — and re-running with more tool
access or more facts would not change that.

| Lever | Corpus primitive | Cost |
|---|---|---|
| Gate a side-effecting skill so only an explicit human command can trigger it, never the model deciding alone | `Skill_Invocation_Control_Fields` | one YAML frontmatter field (`disable-model-invocation`/`user-invocable`) |
| Flag an out-of-scope issue as a clickable chip instead of interrupting the current turn to ask about it | `Spawn_Background_Suggestion_Task` | one tool call, no user wait |
| Retract a previously-raised suggestion before the user acts on it | `Dismiss_Suggestion_Task` | one tool call, idempotent no-op if already actioned |
| Render a Connect-button card instead of performing a connection yourself when a call fails on auth | `MCP_Registry_Suggest_Connectors_Card` | one tool call; leaves the consent click to the user |
| Unilaterally end the session rather than continuing to defer turn-by-turn to an abusive user | `EndConversation_Tool` | expensive/rare: terminal, irreversible — the one lever here that withdraws entirely |

### The un-tool: addressing the user is itself the P lever

| Lever | Surface | Cost |
|---|---|---|
| Ask the user the question, in the chat channel, instead of guessing through it | (none — this is the un-tool) | one turn of the user's attention; the cheapest lever in the corpus and the only one that adds no permanent configuration |

Diagnosis rules, including when to ask, are in `SKILL.md`.

## A — Approaches

**Signature:** the *work itself* would be identical whether it ran inline,
delegated, or parallelized — only the sequencing or ownership is wrong. The
session is doing five independent things in one linear thread, or is stalled
because step 3 needs step 1's result and nothing is tracking that dependency.

| Lever | Corpus primitive | Cost |
|---|---|---|
| Add `context: fork` + `agent: <type>` to a SKILL.md so invoking it dispatches into an isolated subagent instead of loading instructions inline | `context:fork + agent:<type> skill-dispatch frontmatter` | two YAML fields, authored once |
| Flip `run_in_background: true` on a shell call to decouple its completion from the current turn's sequencing | `Bash_Background_Execution` | one boolean parameter |
| Delegate a self-contained sub-task to an independent agent with its own context instead of doing it inline | `Agent_Spawn_Subagent` | a fresh context window + tool budget per spawn — "the expensive path" by its own description |
| Resume a previously-spawned agent from its own transcript instead of respawning a cold one | `SendMessage_Resume_Or_Direct_Agent` | one message call, cheaper than a fresh spawn |
| Have Claude author and run a resumable JS orchestration script (`agent()`/`pipeline()`) fanning out up to 1,000 subagents outside the conversation's context window | `Dynamic_Workflows_Orchestration_Runtime` | expensive: a background runtime feature (v2.1.154+) — reaches decomposition scale nothing else here can |

## R — Resources

**Signature:** a tool call fails on permission or denial, a file sits outside
the working directory, a name shows up in a roster but calling it throws
`InputValidationError`, or a needed external service has no connector. What
to do next is well-defined — the session just can't reach the lever yet.

| Lever | Corpus primitive | Cost |
|---|---|---|
| Call ToolSearch on the tool's exact name to resolve a deferred tool's full schema before calling it | `ToolSearch_Deferred_Schema_Loader` | one extra tool call — the tool was already in scope, just unloaded |
| Add a `Tool(pattern)` rule to `permissions.allow` so a whole class of call stops needing an interactive prompt | `Permission_Allow_Deny_Rule_Syntax` | one `settings.json` line |
| Ask the user to approve filesystem access outside the current working directory (named path or native picker) | `Request_Directory_Access` | one tool call + a user-approval beat |
| Search the global connector registry and surface a Connect card for a not-yet-installed external system | `MCP_Registry_Search_Available_Connectors` | two tool calls (search, then suggest) + a user click to finish connecting |
| Disable the execution sandbox for one Bash call to reach whatever it was constraining | `Bash_Sandbox_Bypass_Flag` | expensive/last-resort: named "dangerously" in its own schema — try the four above first |

## K — Knowledge

**Signature:** the session is re-deriving the same fact from scratch each
time, asking the user to repaste something it was told before, or guessing at
a project convention instead of citing it. The gap is that nothing durable
holds the fact — a tool that could fetch it isn't the bottleneck.

| Lever | Corpus primitive | Cost |
|---|---|---|
| Write a `CLAUDE.md` at the project root so standing project knowledge loads automatically every session, unprompted | `Claude_Md_Project_Instruction_File` | one markdown file, zero runtime tool calls |
| Write a memory entry plus its index link so a fact survives past this session for future ones to retrieve | `Memory_Index_File` | one file write per fact + one index-line update |
| Package reusable procedural knowledge into a SKILL.md that Claude pulls into context automatically when its description matches | `Skill_Definition_File` | authoring a SKILL.md (name+description at minimum) |
| Full-text search prior sessions' transcripts for a fact or decision instead of re-deriving or re-asking for it | `Session_Full_Text_Search` | one tool call, no authoring, but scoped to what already happened |
| Check what connectors are already installed before assuming no knowledge source reaches a given system | `MCP_Registry_List_Installed_Connectors` | one tool call — inventories what you already know you can reach |

## Confusable pairs

Diagnosis rules, including the confusable pairs, are in `SKILL.md`.

## Uncovered

- **K axis retrieval mechanics.** `Memory_Index_File` is a flat bulleted
  list with no scoring, ranking, or staleness signal observed. Nothing in
  the corpus documents how a session should tell "my knowledge index is
  stale" apart from "my query was just badly phrased" — both would look
  identical from the outside.
- **A axis, the top lever is undemonstrated.** `Dynamic_Workflows_Orchestration_Runtime`
  is the single highest-scoring A primitive in the whole corpus (A=10) but
  carries confidence: documented, not observed — no primitive shows an actual
  run, so the exact trigger point for "reach for a workflow script now
  instead of subagents" is inferred from docs, not demonstrated behavior.
