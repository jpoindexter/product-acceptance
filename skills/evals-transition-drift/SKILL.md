---
name: evals-transition-drift
description: "Distinguish a worsening tool transition from changing traffic. Build aligned transition counts and failure counts for two versions."
---

# Distinguish a worsening tool transition from changing traffic

1. Build aligned transition counts and failure counts for two versions.
2. Compare conditional rates with denominators, flag new edges and recalculate overall failure using a common traffic mix.
3. Return the case IDs or aggregate counts, assumptions, exclusions and the decision supported by the evidence. Keep private trace content out of the report. Keep unexecuted checks open.

## Worked check

Failures double from two to four as attempts rise from ten to forty. Show the rate falling from 20 to ten percent and preserve the higher absolute load.

## Source

Original adaptation informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 8, PDF pages 153–157.
