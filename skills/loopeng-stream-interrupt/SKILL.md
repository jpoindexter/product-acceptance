---
name: loopeng-stream-interrupt
description: "Recover a partially streamed answer. Apply this for Loop Engineering pattern 81. Separate provisional chunks from the terminal receipt."
---

# Recover a partially streamed answer

1. Separate provisional chunks from the terminal receipt.
2. Track offsets and deliver a disconnect before the final marker. Resume or replace the partial answer without duplicating text.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

A connection drops after a sentence that sounds final. Preserve an interrupted status until a verified completion event arrives.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 296.
