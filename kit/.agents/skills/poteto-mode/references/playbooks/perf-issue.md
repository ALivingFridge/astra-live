# Perf issue

Tie every fix to a measurement. Capture a baseline trace at the affected entry and vet it and later numbers with the [benchmark checklist](../methods/benchmark-checklist.md). Trace the code to ground hypotheses. Don't claim a performance ceiling without running it first.

Try the performance mantras in order, cheapest first.

1. Don't do it. Stop work whose result nothing uses rather than cheapening it.
2. Do it, but don't do it again.
3. Do it less.
4. Do it later.
5. Do it when they're not looking.
6. Do it concurrently.
7. Do it cheaper.

When an earlier approach meets the target, stop. Plan the fix from the trace. For a structural change start with [Architect](../methods/architect.md). Review the change. Capture a post-fix trace. Compare the artifacts on the same workload. Verify each attempt before trying the next. Report baseline, new value, delta and evidence, or an inconclusive result. Sustained improvement belongs to [Hillclimb](hillclimb.md).
