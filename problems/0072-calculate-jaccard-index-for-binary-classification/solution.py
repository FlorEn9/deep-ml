
import numpy as np

def jaccard_index(y_true, y_pred):
    # Write your code here
    intersection=0
    A=0
    B=0
    for i in range(len(y_true)):
        if y_true[i]==y_pred[i]==1:
            intersection+=1
        A+=y_true[i]
        B+=y_pred[i]
    if A+B-intersection==0:
        return 0
    result=intersection/(A+B-intersection)
    return round(result, 3)
