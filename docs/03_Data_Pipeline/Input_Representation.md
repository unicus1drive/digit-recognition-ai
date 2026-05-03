# Input Representation

Each image is treated as a matrix:

28 × 28

Flattened into:
784-dimensional vector

In UI:
- drawing buffer is mapped directly to this representation

Important constraint:
Model expects:
- centered digit
- consistent scale
- white foreground on black background