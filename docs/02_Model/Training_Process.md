# Training Process

Training consists of optimizing weights to minimize prediction error.

Steps:
1. Forward pass:
   Input → prediction

2. Loss computation:
   Compare prediction vs true label

3. Backpropagation:
   Compute gradients ∂Loss/∂weights

4. Optimization:
   Update weights using gradient descent

This process repeats over multiple epochs.

The system converges toward a function that approximates the training distribution.