# Refactoring

The structure changes. The behavior does not. Separate real bugs and new features. For an intended redesign use [Feature](feature.md), for a migration without an obvious path use [Figure it out](../../../figure-it-out/SKILL.md).

1. Pin the behavior contract first. Use existing behavior coverage when it suffices. Otherwise capture a test, snapshot or equivalence check before moving structure. Type checking and linting cannot pin behavior.
2. Name the missing [domain shape](../principles/model-the-domain.md). Boring code stays when the shape is already clear and local. The reshape should delete branches or invalid states.
3. Sketch the target as if built today. For a consequential boundary choice, use [Architect](../methods/architect.md).
4. [Subtract before you add](../principles/subtract-before-you-add.md). Collapse one-caller wrappers, remove dead code and redundant validation within scope.
5. Move in small reversible steps, each keeping the pin green. For an internal API [migrate callers together](../principles/migrate-callers-then-delete-legacy-apis.md). Check prose, strings and back-references too.
6. Compare old and new outputs, replay the baseline or drive the same surface. [Verify real behavior](../../../prove-it-works/SKILL.md).
7. Check [reader load](../principles/minimize-reader-load.md). Discard an unhelpful trial. Report the structure, equivalence evidence and remaining limitations.
