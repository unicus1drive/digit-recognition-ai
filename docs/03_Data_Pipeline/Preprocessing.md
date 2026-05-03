# Preprocessing

Raw pixel values ∈ [0,255]

Normalization:
x → x / 255

Result:
x ∈ [0,1]

Reason:
- improves numerical stability
- accelerates convergence

Optional:
Gaussian blur applied to match real-world drawings to training distribution.