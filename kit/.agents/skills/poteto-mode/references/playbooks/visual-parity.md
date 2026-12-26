# Visual parity

For an explicit pixel-equivalence goal, capture a protected reference across states before changing anything. Without a baseline there is no parity claim. Keep the renderer, interaction, viewport, timing and comparison fixed. Never change the reference or test to pass. Surface a suspect baseline.

Move shared primitives first, then one component at a time. Drive the actual interface and compare each capture with its matching reference. Investigate nonzero differences until resolved or report them. A visually plausible result alone cannot establish pixel identity. Report the measured differences, references and remaining cases.
