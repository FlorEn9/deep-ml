import numpy as np

def log_softmax(scores: np.ndarray) -> np.ndarray:
    # Your code here
    maxim=max(scores)
    logsoft=[]
    s=0
    for i in scores:
        s+=np.exp(i-maxim)
    s=np.log(s)
    
    logsoft=scores-s-maxim
    return logsoft


    pass