# Poteto mode · Principles

Read the full leaf that applies to a decision. The descriptions in the preserved source files carry part of the principle. Their Cursor headers are reference metadata here. Project authorization always governs.

**Core**

- When tempted to add another layer, [minimize the change](principles/laziness-protocol.md). For repeated patches [revisit the design](principles/redesign-from-first-principles.md). When the same assumption keeps failing [test it directly](principles/attack-the-premise.md).
- Before logic decide [the foundational shape](principles/foundational-thinking.md). When changing it [subtract first](principles/subtract-before-you-add.md) and [reduce reader load](principles/minimize-reader-load.md). Migrations converge on the [target outcome](principles/outcome-oriented-execution.md).
- For product decisions favor [the experience](principles/experience-first.md). For an unfamiliar interaction [compare competing prototypes](principles/exhaust-the-design-space.md). For work worth reproducing [build the lever](principles/build-the-lever.md).

**Architecture**

- Represent [the domain](principles/model-the-domain.md), validate [at the boundary](principles/boundary-discipline.md) and [exclude invalid states](principles/type-system-discipline.md).
- Before retries design [idempotent operations](principles/make-operations-idempotent.md). For internal API changes [migrate callers together](principles/migrate-callers-then-delete-legacy-apis.md). Before sharing mutable state [separate it](principles/separate-before-serializing-shared-state.md).

**Verification**

- [Prove the real result](../../prove-it-works/SKILL.md), [fix the cause](principles/fix-root-causes.md), [sequence verifiable units](principles/sequence-verifiable-units.md), [test behavior](principles/test-behavior-not-implementation.md) and [explain measured numbers](principles/explain-the-number.md).

**Single operator**

- For large records [guard context](principles/guard-the-context-window.md). For reversible decisions [proceed within scope](principles/never-block-on-the-human.md). For recurring mistakes [encode lessons in structure](principles/encode-lessons-in-structure.md).
