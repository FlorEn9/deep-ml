import numpy as np

def rmse(y_true, y_pred):
    # Write your code here
    if y_pred.size!=y_true.size or y_pred.size==0:
        raise ValueError
    if y_pred.ndim==1:
        sum=0
        for i in range(len(y_true)):
            sum+=(y_true[i]-y_pred[i])**2
        rmse_res=np.sqrt(sum/len(y_true))
        return round(rmse_res,3)
    else:
        sum=0
        for i in range(y_true.shape[0]):
            for j in range(y_true.shape[1]):
                sum+=(y_true[i,j]-y_pred[i,j])**2
        rmse_res=np.sqrt(sum/(y_true.shape[0]*y_true.shape[1]))
        return round(rmse_res,3)
