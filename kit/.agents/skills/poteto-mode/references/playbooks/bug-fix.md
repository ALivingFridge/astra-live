# Bug fix

If evidence rules out a cause, discard the change made for it.

1. Reproduce the symptom yourself on the affected surface. Tighten conditions or instrument an authorized copy if it won't reproduce directly. If the target remains inaccessible, identify that specific gap.
2. Trace the subsystem and [history](../methods/why.md). Choose the split that rules out the most candidates. Observe program state until the surviving [mechanism](../principles/fix-root-causes.md) is confirmed. For a sustained investigation with an explicit end condition, [Autonomous run](../../../autonomous-run/SKILL.md) can guide iteration.
3. Plan the smallest justified fix. If it crosses a boundary, consider [Architect](../methods/architect.md). For a cheap local reproduction run the [failing check first](../methods/tdd.md).
4. Make the correction and run the original reproduction at the same entry. Exercise nearby valid behavior too. A unit test alone cannot establish absence of a symptom at another surface.
5. Preserve the before and after evidence. Report cause, change and [verification](../../../prove-it-works/SKILL.md), including any uncertainty.
