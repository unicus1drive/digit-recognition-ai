# Loss and Optimization

Loss function:
Sparse Categorical Crossentropy

L = -log(P(correct_class))

Interpretation:
- Penalizes low probability assigned to correct label

Optimizer:
Adam (Adaptive Moment Estimation)

Properties:
- Adaptive learning rate
- Combines momentum + RMS scaling

Goal:
Minimize expected loss over dataset.