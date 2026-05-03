# Neural Networks

A neural network is a parameterized function composed of layers.

Each layer performs:

y = σ(Wx + b)

Where:
- x = input vector
- W = weights (parameters)
- b = bias
- σ = non-linear activation function

The network is a composition of such transformations:

f(x) = L_n(...L_2(L_1(x)))

The purpose of stacking layers is to allow the system to learn hierarchical representations:
- Early layers: simple features (edges, strokes)
- Later layers: abstract features (digit shapes)