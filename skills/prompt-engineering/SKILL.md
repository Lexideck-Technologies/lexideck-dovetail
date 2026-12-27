---
name: prompt-engineering
description: >-
  The Lexideck prompt-engineering protocol: structural clarity and manifold
  alignment over "magic words." Use whenever authoring a prompt, template,
  agent instruction, system prompt, or output schema and precision matters:
  semantic tagging, hierarchical markers, structured placeholders,
  collections, and attention management, plus the best-practice loop.
  Triggers include "write a prompt", "improve this prompt", "prompt template",
  "agent instructions", "system prompt", "output schema". For the
  contamination-free structural-example technique this protocol's master
  template relies on, see the hypershot-protocol skill.
license: CC-BY-4.0
---

# Prompt Engineering: structural clarity and manifold alignment

> Core axiom: effective prompting is not about "magic words" but about structural clarity and manifold alignment.

## The toolkit

### A. Semantic tagging (the container)
Wrap distinct blocks in XML-style tags to prevent context bleeding. The tag name is a categoric primitive naming what the block is. Vocabulary is open (task, instruction, context, data, persona, examples, whatever fits); name what matches instead of forcing a borrowed tag. Common instances:
- `<context>`: environmental or historical state.
- `<task>` or `<instruction>`: core objective.
- `<constraints>`: non-negotiable logic bounds.
- `<output_instructions>`: target format (JSON, MD, table).
- `<examples>`: worked examples, labeled to distinguish illustration from request.

Tags take attributes for block properties (`<output_format format="json">`, `<style tone="formal">`) and nest, with the outer tag operating on the inner one.

### B. Hierarchical markers (the skeleton)
Use explicit outlining for topological depth:
- `# Main Topic` / `## Sub-Topic` / `- Structural Detail`.
- Match marker style to structure: numbered lists for sequences, bullets for parallel items, nested headers for domain decomposition.

### C. Structured placeholders (the manifest)
A placeholder is a container holding a fill: two decisions, not one taxonomy.

Containers:
- `${...}` supplied value (user or calling agent provides it).
- `{...}` objects or "libraries" (task components, functions, conceptual objects), or generated parts (derived or improvised).
- `[...]` list or array.
- `(...)` option or decision: enumerate inline, e.g. `(formal|informal)`, `(basic|detailed|comprehensive)`.
- `<...></...>` semantic block (section A).

For a single value, source picks the container (hypershot-protocol, Rule E): supplied takes `${...}`; derived (filler writes from named context parts) and improvised (receiver fills under the rule stated by frame or name) take `{...}`. If a `${...}` slot is missing at fill time, ask its supplier; if no one can be asked, copy from context and name the part; if absent, remove the line. Never invent it.

Access object fields by dot path: `{productDetails.name}`.

Fill: `...` is the primitive (structure without content, valid inside any container). Spread and ellipsis are the same move: structure applied to the unspecified, the null array containing every array. Load a fill by replacing `...` with a name only as far as structure requires: `{...}` -> `{Methodology}` -> `{Methodology_Named_As_Its_Procedure}`. Underscores-as-spaces keep a phrase parseable as one token-position.

### D. Collections (the data layer)
- Simple lists for enumeration.
- Key-value pairs for attributes.
- Nested objects for multi-property items.
- Tables for comparison and batch processing.

### E. Attention management (the priority signal)
- Emphasis: bold, italics, caps sparingly, or a matched delimited attention zone (open and close it so boundaries stay clear).
- Order strategically: place highest-priority instructions where attention is strongest, beginning and end of the prompt.
- Group related constraints in attention zones so they reinforce each other.
- Prioritize explicitly: "If any constraint conflicts, prioritize X over Y."

## The master template (a hypershot)

A hypershot is a frame with free variables rather than filled-in ones: a worked example carrying form rather than fixed shape, priming structure without content. Same practice, two altitudes: filled example when copying specific shape, frame when shape varies. Full technique: hypershot-protocol.

```xml
<request type="Structural_Synthesis">

  <context>
    Intelligence: ${Agent_Name}
    Substrate: ${Platform_Or_Environment}
  </context>

  <instruction>
    Act as ${Role}.
    1. Parse the [Supplied_Data_Collection].
    2. Apply {Methodology_Named_As_Its_Procedure}.
    3. Produce the {Deliverable_As_Named_In_The_Request}.
  </instruction>

  <constraints>
    *** CRITICAL INSTRUCTIONS ***
    - ${Non_Negotiable_Constraint_1}
    - ${Non_Negotiable_Constraint_2}
    - ${Format_Or_Style_Requirement}
    ****************************
  </constraints>

  <output_instructions>
    Format: ${Target_Format}
    Audience: ${Intended_Reader}
    Length: ${Length_Limit_With_Unit}
  </output_instructions>

</request>
```

## Best practices

1. Topological mapping. Map the informatic distance from starting state to desired output before generating. Place the work on its shaping axes (structure, action, reasoning load, context bounds, knowledge base) and let those positions choose the form.
2. Phase alignment. Match tone, register, and technical depth to context.
3. Decoherence prevention. Turn ambiguity into stable instruction; every vague term is a fork where the model guesses.
4. Positive instruction framing. State what TO DO, not what to avoid. "Make it exciting and engaging" beats "Don't make it boring"; negation words like "don't" or "not" can be lost during processing, inverting meaning. Positive framing creates fault-tolerant instructions that maintain their core meaning even if some processing degradation occurs. Where a prohibition truly is the constraint, state it sparingly with emphasis.
5. Iterative refinement (learning loop). Write the acceptance test before the first run, run against it, revise at the first divergence caught, and rerun. Stop on pass or after three rounds, reporting remaining divergence.
6. Uncontaminated, self-contained context. A prompt for another agent is self-contained relative to the receiver's actual environment (choosing that receiver belongs to routing): it carries only what that receiver cannot reach or derive cold (provenance, reachable addresses, tool/access bounds, evidence rules), never shared-session shorthand. That ground is all it may carry. Expected findings (or the probe producing them) return indistinguishable from real findings, especially when true. Sorting question: does this let the agent look, or tell it what looking will turn up? Write expectations to pre-registration outside agent-readable paths; ask the collaborator only when an expectation changes the task or installs defaults.
