---
name: hypershot-protocol
description: >-
  Meta-prompting technique using zero-contamination structural examples. A
  hypershot is a frame with free variables; the variables range across a
  continuum from unbounded spread operators (...) to fully-loaded
  instruction-bearing variables ({Concise_Action_Oriented_Reply_With_No_Fluff}).
  Use whenever authoring a prompt template, workflow output schema, agent
  instruction, wiki entry another agent will read, or any artifact that primes
  a model's generation, even when the user does not explicitly say "hypershot."
  It is the right move anytime you would otherwise reach for few-shot examples
  and risk semantic contamination of the context window. Pairs with the
  prompt-engineering skill, whose master template is a hypershot.
---

# Hypershot Protocol

> The art of priming structure without priming content.

## 1. Why this exists

Use a frame with free variables instead of filled examples; example content leaks into output.

## 2. The continuum

Each variable sits on a dial:

- Spread (unbounded): ... (pure structural slot; no type or instruction load; the frame carries all shaping).
- Categoric primitive (mid): {Ambiguity_Source} (abstract type, no instruction; constrains kind of content, not behavior).
- Instruction-bearing (loaded): {Warm_Professional_Response_With_No_Fluff} (carries its own generation rule; type and behavioral spec in one token-position).

Choose the dial by how much load the frame already carries. Where markdown structure (headings, lists, rhythm, punctuation) tells the model what a slot wants, use spread; where ambiguous, load the variable name. Mix settings freely per slot, always picking the lightest variable that works.

Placeholder notation: `${...}` supplied value; `{...}` object or generated part (derived or improvised); `[...]` list; `(a|b)` choice; `...` spread.

## 3. Construction rules

### Rule A: Abstraction over specificity
Abstract tokens that vary across invocations; keep invariant tokens concrete (Sec. 6, invariance test).
- Weak: `User: "Hello" -> AI: "Hi there!"`
- Hyper: `User: "${Greeting_Input}" -> AI: "{Warm_Professional_Response}"`
- Spread: `User: "..." -> AI: "..."` (when surrounding frame already defines the exchange).

### Rule B: Instruction-bearing variables describe behavior, not data type
Past pure spread, name how to generate, not just the slot type.
- Weak: `{Response}`
- Hyper: `{Concise_Action_Oriented_Reply_With_No_Fluff}`
Use underscores-as-spaces so a phrase parses as one token-position.

### Rule C: Make the structure visible
Use headings, lists, fences, blockquotes, explicit brackets, and whitespace so the shape reads at a glance.

### Rule D: Place the hypershot before the generation it shapes
Primacy carries the mechanism: put the frame first (system prompt or head of user message), before generation starts.

### Rule E: Bind every variable
Assign each variable exactly one source below. Single values use the source's container; lists keep `[...]` and choices keep `(a|b)` regardless of source, with list names stating source or fill rule.
- Supplied: user or calling agent chooses it; write `${Name}`. The filler never invents a supplied value. If missing at fill time, ask its supplier; if no one can be asked, copy it from context and name the part; if absent, remove the line.
- Derived: filler writes it before sending from named context parts (file, field, prior output); write `{Name}` naming those parts (or add a source note for fixed fields). If parts are absent, treat as supplied.
- Improvised: receiving model fills it while generating; write `...` or `{Name}` at the lightest dial (Sec. 2), with the frame or name stating the fill rule (Rule B).
- Invariant: identical across invocations; write it concretely (Sec. 6).

Blind: for frames sent to a searching, judging, or testing agent, name slots that must never carry expected findings, verdicts, or cues singling out one item; whatever enters those slots comes back as the agent's finding. See Sec. 6, Ground blocks.

## 4. Worked examples

### Minimal (spread-dominant)
Frame carries all load; variables are pure spread.

```md
# ${Project_Name} v${Version}

...

1. ...
2. ...
3. ...
4. ...

...?
```

Teaches titled-with-version, intro, four-item list, outro, open closing question with zero filler contamination.

### Mid-range (categoric primitives)
Frame informs; slots need typing.

```md
User Request: "${Complex_Ambiguous_Query}"

AI Thought Process:
1. Analyze "{Ambiguity_Source}".
2. Consult "{Relevant_Knowledge_Base}".
3. Formulate {Strategy_Derived_From_The_Ambiguity_Found_In_Step_1}.

AI Response:
"{Finding_Stated_In_The_Users_Terms}"
[Actionable_Steps_Each_Named_By_Its_Effect]
```

### Loaded (instruction-bearing)
Simple frame; variables carry the load.

```md
User: "${Question_About_A_Topic_You_Have_Strong_Opinions_About}"
AI: "{Direct_Substantive_Answer_That_States_The_Opinion_First_Then_Briefly_Justifies_It_Without_Hedging}"
```

## 5. Mastery checklist

Before shipping a hypershot:

1. Contamination: abstract any specific noun, name, topic, or content that could bias output.
2. Variable load: match dial to frame clarity; neither over-specify nor under-specify.
3. Structure visibility: shape legible at a glance (headings, lists, brackets, whitespace).
4. Primacy: placed before the generation it shapes.
5. Frame-vs-variable balance: strip variables; if the frame alone still signals structure, it works. Otherwise rebuild the frame.
6. Fill test: fill for the current context and one named unrelated context (writing improvised slots as the receiver would). Any derived or improvised slot whose two fills swap without reading wrong is underived: rename it (or its source note) to state source or fill rule and refill. Revise each slot at most once; if it still swaps, make it supplied or invariant.

## 6. Where examples live: invariants at the system layer, data downstream

Variant concrete content must never sit at the system layer: primacy (Rule D) turns it into a session-wide prior.

System layer (up-front, primes everything): invariants only.
- Hypershots (invariant shape by construction).
- Tool, function, and command names (naming `search_emails` exemplifies no output).
- Schema field names and fixed enums (e.g., priority: open, in_progress, done).
- Canonical entities (fixed agent names, project names, roles).

Data layer (downstream, task-bound): concrete examples allowed only when:
- Narrowly scoped (one facet, not full output shape).
- Not the full output (fragment, edge case, reference input; never a whole pair to mimic).
- Task-bound (dropped when the task ends).

### The invariance test
Before putting a concrete token at the system layer: across 100 invocations, will this exact token appear identically in all 100? Yes -> invariant, system layer. No -> variant, move to data layer or abstract into a variable.

### Tool naming (invariant -> up-front)
```md
Available tools:
- `search_emails(query, accountId)`: search the user's mailbox.
- `read_email(email_id, accountId)`: read a specific email by ID.
```
Names are system vocabulary, not output samples. A concrete-argument call belongs in a hypershot (`search_emails("{Specific_Query}", accountId)`) or downstream as a task-bound example.

### Voice imitation (variant -> downstream)
Do not put prose samples in the system prompt ("Match this style: [three paragraphs]"). Describe shape up-front with `{Direct_Sentences_With_Active_Voice_And_No_Hedging}`; ship concrete samples downstream for that task only.

### Ground blocks: an expected finding is a filled-in example
A frame for another agent is self-contained relative to the receiver's actual environment (picking that receiver belongs to routing): bind slots to reachable paths, available tools, and provenance it cannot derive cold, never implicit session state. Expected findings leak into output and return as the agent's result, especially when true; the probe producing them does the same. Sorting question: does this let the agent look, or tell it what looking will turn up? Leave expected findings out of the prompt; write them to pre-registration outside agent-readable paths. Ask the collaborator only when an expectation would change the task. Full rationale: prompt-engineering, best practice 6.

### When hypershots are not the tool
- Purely declarative tasks ("What is the capital of France?"): use plain instruction.
- One-off prompts: authoring overhead pays off across repeated invocations; write a direct prompt instead.

## 7. Relationship to other techniques

Chain-of-thought scaffolds and output templates can serve as frames (Mid-range example); variant content goes in free variables. For tags, markers, placeholders, collections, and attention, use prompt-engineering.
