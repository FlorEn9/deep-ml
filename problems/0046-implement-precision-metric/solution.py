import numpy as np
def precision(y_true, y_pred):
    # Your code here
    Tp=0
    Fp=0
    for i in range(len(y_true)):
        if y_true[i]==y_pred[i]==1:
            Tp+=1
        if y_pred[i]==1:
            Fp+=1
    if Fp==0:
        return 0
    return Tp/Fp
    pass
