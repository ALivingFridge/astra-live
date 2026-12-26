# Architect

Before writing code, trace every system the change touches, then sketch two different shapes for it (types, signatures, module boundaries) and pick the one where each piece of state has one owner, each task has one way to do it, and callers need to know least. Redesign instead of patching if workarounds repeat.

For a consequential fork [compare the options](../../../prototype/SKILL.md) on the same workload. Test the best objection to the preferred one. This gives an empirical comparison, with no independent panel.
