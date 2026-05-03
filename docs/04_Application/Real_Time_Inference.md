# Real-Time Inference

Pipeline:

1. User draws → buffer updated
2. Buffer copied
3. Preprocessing applied
4. Model prediction executed

Prediction:
argmax(softmax output)

Confidence:
max(probabilities)

This is not reasoning—only evaluation of learned function.