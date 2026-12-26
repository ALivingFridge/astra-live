# Feature

Trace the affected system, its users and the deliverable. For a structural decision use [Architect](../methods/architect.md). For a novel interaction try [Prototype](../../../prototype/SKILL.md) first.

When work has dependencies, identify what blocks progress and what can proceed independently. [Separate overlapping writes](../principles/separate-before-serializing-shared-state.md).

[Model the domain](../principles/model-the-domain.md) before scattering branches. Make surgical edits against the original, carry shared changes to every consumer and verify each.

Work in [verifiable units](../principles/sequence-verifiable-units.md). Review the result against the original goal with the strongest counterexample you can reproduce. If the design is contested, compare the alternatives on the same evidence. [Exercise the actual entry](../../../prove-it-works/SKILL.md). Inconclusive or wrong-surface evidence cannot pass. Deliver the usable result and unresolved choices.
