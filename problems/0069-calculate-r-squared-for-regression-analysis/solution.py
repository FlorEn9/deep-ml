
import numpy as np

def r_squared(y_true, y_pred):
    # Write your code here
    SSR=0
    SST=0
    y_mean=np.sum(y_true)/len(y_true)
    for i in range(len(y_true)):
        SSR+=(y_true[i]-y_pred[i])**2
        SST+=(y_true[i]-y_mean)**2
    return 1-SSR/SST
    pass
