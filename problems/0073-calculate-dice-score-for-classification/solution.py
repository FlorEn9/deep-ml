
import numpy as np

def dice_score(y_true, y_pred):
    # Write your code here
    if np.sum(y_true)+np.sum(y_pred)==0:
        return 0
    sum=0
    x=0
    for i in range(len(y_pred)):
        if y_pred[i]==y_true[i]==1:
            sum+=2
        if y_pred[i]==1:x+=1
        if y_true[i]==1:x+=1
    res=sum/x 
    return round(res, 3)
