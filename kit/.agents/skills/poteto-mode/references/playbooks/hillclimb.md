# Hillclimb

One change, one measurement, keep or revert. Never stack untested changes or claim a win from code inspection.

1. Identify the workload dimensions that could cause the complaint. Reproduce it. Fix the metric, desired direction, target and repetition needed for a credible result before optimizing.
2. Prove sensitivity with contrasting realistic workloads. Check the easier and failing cases separate. Check completed work and errors. For performance metrics use the [benchmark checklist](../methods/benchmark-checklist.md). Freeze it, capture spread and the baseline with a passing regression check.
3. Keep the hypothesis, change, measurements, regression result and verdict together for each trial. Use the existing results or a [decision log](../show-me-your-work/guide.md).
4. Name a specific mechanism. For performance, borrow the ordering in [Perf issue](perf-issue.md) without its stop rule.
5. Isolate one trial, measure before and after with the frozen method and repeat regression checks. Keep it only when the effect exceeds noise and behavior holds. Discard your own failed trial. Preserve the observation either way.
6. At a plateau try another mechanism, a grounded combination or re-read the source. Correctness comes first. A simplification at equal performance can be useful, but it is no speedup.
7. Stop at the agreed target or limit. In open-ended tuning, stop when the remaining gains no longer justify the cost. Do not relax the predicate. Report target, baseline, final, attempts kept and discarded, trail and remaining uncertainty.
