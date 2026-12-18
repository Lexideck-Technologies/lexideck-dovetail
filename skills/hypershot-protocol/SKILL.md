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

Each hypershot variable sits somewhere on a dial:

- **Spread (unbounded):** `...` — pure structural slot; no type, no instruction load; the frame carries all shaping.
- **Categoric primitive (mid):** `{Ambiguity_Source}` — abstract type, no instruction; constrains the *kind* of content, not the behavior.
- **Instruction-bearing (loaded):** `{Warm_Professional_Response_With_No_Fluff}` — the name carries its own generation rule; type and behavioral spec in one token-position.

**Which setting depends on how much load the frame itself already carries.** If the markdown structure (heading hierarchy, list shape, rhythm, punctuation) already tells the model what each slot wants, spread is sufficient and cleanest; where the frame is ambiguous, push toward instruction-bearing names to compensate. A single hypershot mixes settings freely — each slot picks its own point. Use the lightest variable that does the job; over-specifying when the frame already carries load just adds noise.

Placeholder notation: `${...}` supplied value; `{...}` object or generated part, derived or improvised; `[...]` list; `(a|b)` choice among the listed options; `...` spread.

## 3. Construction rules

### Rule A: Abstraction over specificity
Abstract every token that varies across invocations; keep invariant tokens concrete (§ 6, the invariance test).
- Weak: `User: "Hello" -> AI: "Hi there!"`
- Hyper: `User: "${Greeting_Input}" -> AI: "{Warm_Professional_Response}"`
- Also valid (spread): `User: "..." -> AI: "..."` *when the surrounding frame already says what kind of exchange this is*

### Rule B: Instruction-bearing variables describe behavior, not data type
Past pure spread, the variable name should describe *how to generate*, not just *what slot this is*.
- Weak: `{Response}`
- Hyper: `{Concise_Action_Oriented_Reply_With_No_Fluff}`

Underscores-as-spaces keep a full phrase parseable as one token-position. Treat the name as a tiny embedded prompt.

### Rule C: Make the structure visible
The frame is the other half of the hypershot; if the structure is not legible, the variables cannot work. Use markdown (headings, lists, code fences, blockquotes), explicit brackets around variables, and intentional whitespace so the shape reads at a glance.

### Rule D: Place the hypershot before the generation it shapes
Primacy is part of the mechanism, not a nice-to-have — a hypershot buried mid-context has weaker priors than the surrounding noise. Put it at the start: the system prompt, or the head of the user message, wherever it lands before the model begins generating.

### Rule E: Bind every variable
Before writing a variable, give it exactly one of the sources below. The source says who fills it, and for a single value it sets the container; a list keeps `[...]` and a choice keeps `(a|b)` whatever its source, and a list's name states its source or fill rule.
- **Supplied:** the user or calling agent chooses the value, in the request or in their configuration; write it `${Name}`. The agent filling the frame never supplies a value itself; what it writes is derived or improvised. If a `${...}` slot is not supplied at fill time, ask its supplier; if no one can be asked, copy the value from a part of the context that states it, and name that part; if none states it, remove its line. Never invent it.
- **Derived:** the agent filling the frame writes it before sending, from one or more named parts of the context: a file, a field, an earlier step's output. Write it `{Name}`; the name states those parts, or, where the name is a fixed field, a source note on its line does. If those parts are absent at fill time, treat the slot as supplied.
- **Improvised:** the receiving model fills it while generating. Write it `...` or `{Name}`, at the lightest setting that does the job (§ 2); the frame or the name states its fill rule (Rule B).
- **Invariant:** a token identical in every invocation is not a variable; write it concretely (§ 6, the invariance test).

**Blind:** when the frame goes to an agent that searches, judges or tests, name the slots that must never carry an expected finding, a verdict, or anything that singles out one item; what such a slot carries comes back as the agent's result. Full reason: § 6, Ground blocks.

## 4. Worked examples

### Minimal (spread-dominant)
The frame carries all the load; the variables are pure spread.

```md
# ${Project_Name} v${Version}

...

1. ...
2. ...
3. ...
4. ...

...?
```

The model learns: titled-with-version, brief intro, four-item list, brief outro, open-ended trailing question — zero contamination from filler. The trailing `...?` cues that the close is an invitation, not a declaration.

### Mid-range (categoric primitives)
The frame is informative but the slots need typing.

```md
**User Request:** "${Complex_Ambiguous_Query}"

**AI Thought Process:**
1. Analyze "{Ambiguity_Source}".
2. Consult "{Relevant_Knowledge_Base}".
3. Formulate {Strategy_Derived_From_The_Ambiguity_Found_In_Step_1}.

**AI Response:**
"{Finding_Stated_In_The_Users_Terms}"
[Actionable_Steps_Each_Named_By_Its_Effect]
```

### Loaded (instruction-bearing)
The frame is structurally simple; the variables do the heavy lifting.

```md
User: "${Question_About_A_Topic_You_Have_Strong_Opinions_About}"
AI: "{Direct_Substantive_Answer_That_States_The_Opinion_First_Then_Briefly_Justifies_It_Without_Hedging}"
```

## 5. Mastery checklist

Before shipping a hypershot:

1. **Contamination.** Any specific noun, name, topic, or content that could bias the model? Abstract it.
2. **Variable load.** Does each variable carry the right instruction for its slot — not over-specifying when the frame already shapes it, not under-specifying when the frame is ambiguous?
3. **Structure visibility.** Is the frame's shape legible at a glance — headings, lists, brackets, whitespace?
4. **Primacy.** Will the hypershot land *before* the generation it shapes?
5. **Frame-vs-variable balance.** Strip the variables: does the frame alone still give useful structural information? Yes → the frame works; no → the variables carry too much and the frame needs work.
6. **Fill test.** Fill the frame for the context at hand and for one named unrelated context, writing improvised slots as the receiving model would. A derived or improvised slot whose two fills could swap without either reading wrong is underived: rename it, or for a fixed field rewrite its source note, to state its source or fill rule, and fill again. Revise each slot at most once; a slot that still swaps becomes supplied or invariant.

## 6. Where examples live: invariants at the system layer, data downstream

**Concrete content that varies across invocations must not live at the system layer**: primacy (Rule D) makes it a prior for the whole session.

Split by *layer*:

**System layer** (up-front, primes everything downstream) — invariants only:
- Hypershots (frames with free variables, invariant in shape by construction).
- Tool / function / command names. `search_emails` is identical every invocation; naming the tool is not exemplifying a response.
- Schema field names and fixed enums. A `priority` field is `priority` every time; "Status must be one of: open, in_progress, done."
- Canonical entities — agent names, project names, fixed roles the system always references.

**Data layer** (downstream, bound to a specific task) — concrete examples are fine when:
- **Narrowly scoped** — one facet of behavior, not the whole output shape (the shape already came from the system-layer hypershot).
- **Not the entire output** — a voice fragment, an edge case, a reference input; never a full pair the model pattern-matches wholesale.
- **Bound to its task** — gone when the task is done; never absorbed into general behavior.

### The invariance test
Before placing any concrete token at the system layer: **across a hundred invocations, will this exact token appear identically in all hundred?** Yes → invariant, system layer is correct. No → variant; pull it to the data layer or abstract it into a hypershot variable.

### Worked example: tool naming (invariant → up-front)
Name the tool concretely in the system prompt:

```md
Available tools:
- `search_emails(query, accountId)`: search the user's mailbox.
- `read_email(email_id, accountId)`: read a specific email by ID.
```

The names are invariant — not examples of *what to generate* but the system's own vocabulary, so this is their correct place. What would be wrong here is a *sample call* with concrete arguments; that belongs in a hypershot (`search_emails("{Specific_Query}", accountId)`) or downstream as a task-bound example.

### Worked example: voice imitation (variant → downstream)
Wrong: concrete voice samples in the system prompt ("Match this style: [three paragraphs of the author]") — primacy contaminates every later response, even off-task. Right: describe the voice's *shape* up-front via an instruction-bearing variable, `{Direct_Sentences_With_Active_Voice_And_No_Hedging}`, and ship the concrete samples downstream as task-bound reference, dropped when the writing job completes.

### Ground blocks: an expected finding is a filled-in example
Context assembled for another agent takes the same argument as a frame: it carries the facts that agent cannot derive cold and needs in order to look. What you believe it will find is a filled-in example of the answer — it leaks into the response distribution and comes back as the agent's finding, most of all when true; the probe that produced it falls on the same side. One question sorts them: *does this let the agent look, or does it tell the agent what looking will turn up?* Leave what you expect the agent to find out of its prompt. Write it to the run's pre-registration, outside every path the agent can read. Ask the collaborator only when the expectation would change what the agent is asked to do. Why, in full: the prompt-engineering skill, best practice 6.

### When hypershots are not the tool
- **Purely declarative tasks** — "What is the capital of France?" gains nothing from a frame. Use plain instruction.
- **One-off prompts** — the authoring overhead pays off across many invocations; for a single throwaway, just write the prompt.

## 7. Relationship to other techniques

A chain-of-thought scaffold or an output template can serve as the frame (the Mid-range example); its variant content goes in free variables. For tags, markers, placeholders, collections and attention, use the prompt-engineering skill.
