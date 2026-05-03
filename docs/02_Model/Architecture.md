# Model Architecture

The model used is a feedforward neural network:

Input:
- 28×28 image → flattened to 784-dimensional vector

Layers:
1. Dense(128, ReLU)
2. Dense(128, ReLU)
3. Dense(10, Softmax)

ReLU:
f(x) = max(0, x)

Softmax:
Transforms output into a probability distribution:

P(class_i) = e^(z_i) / Σ e^(z_j)

Output:
- Vector of length 10
- Each value = probability of digit class