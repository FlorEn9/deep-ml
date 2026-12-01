import numpy as np

def ridge_loss(X: np.ndarray, w: np.ndarray, y_true: np.ndarray, alpha: float) -> float:
    # Your code here
    n,d=X.shape
    sum=0
    for i in range(n):
        sum+=(y_true[i]-X[i,:].T@w)**2
    wsum=0
    for i in range(d):
        wsum+=w[i]**2
    L=(1/n)*sum+alpha*wsum
    return L
    pass
