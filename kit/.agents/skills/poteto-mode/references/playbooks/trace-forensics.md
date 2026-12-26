# Trace forensics

Diagnose the existing artifact. Keep it fixed. Use a format-appropriate local reader. [Reduce large inputs](../principles/guard-the-context-window.md) into queryable rows per sample, frame or node before drawing conclusions.

Find the dominant frames and walk to the hot path. For leaks follow the retainer chain to the root. For a hang locate the active thread and wait reason. Map the observation through the artifact's own symbols to a source location. Say when symbols are missing. Diff paired captures when available, otherwise describe the strongest hypothesis the trace supports.

Give the signal, location, paths and strength of the conclusion. Only when authorized continue to [Bug fix](bug-fix.md) or [Perf issue](perf-issue.md).
