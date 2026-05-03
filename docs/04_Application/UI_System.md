# UI System

The interface uses a discrete grid (28×28).

User input:
- Mouse movement mapped to pixel activation

Mechanism:
- Each mouse event modifies buffer state
- Buffer = internal image representation

Rendering:
- Scaled display (e.g., 280×280)
- Each logical pixel expanded visually