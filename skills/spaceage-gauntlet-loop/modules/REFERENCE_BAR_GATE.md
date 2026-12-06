# Reference Bar Gate

## Purpose
Prevent self-referential quality scoring from becoming the final approval mechanism.

## Protocol
1. Resolve a named, fetchable, comparable bar.
2. Acquire the real artifact before judging.
3. Produce equivalent views/outputs for ours and the bar.
4. Strip labels and randomize A/B where practical.
5. Ask a fresh critic to select the stronger result on the target criterion.
6. Capture exactly one largest gap when ours loses.
7. Return the gap to the builder.
8. Repeat until ours wins or a guard fires.

## Invalid Comparison
Return `tie-invalid` if:
- critic cannot access one candidate
- candidates are not actually comparable
- rendering/test environment differs materially
- reference evidence is stale/broken
- labels reveal which candidate is ours and bias cannot be controlled

Never convert an invalid comparison into a pass.
