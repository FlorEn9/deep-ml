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
    
def recall(y_true, y_pred):
    # Your code here
    Tp=0
    Fp=0
    for i in range(len(y_true)):
        if y_true[i]==y_pred[i]==1:
            Tp+=1
        if y_true[i]==1:
            Fp+=1
    if Fp==0:
        return 0
    return Tp/Fp
    

def f_score(y_true, y_pred, beta):
    """
    Calculate F-Score for a binary classification task.

    :param y_true: Numpy array of true labels
    :param y_pred: Numpy array of predicted labels
    :param beta: Weight of recall relative to precision (beta > 1 favours recall)
    :return: F-Score rounded to three decimal places
    """
    P=precision(y_true,y_pred)
    R=recall(y_true,y_pred)
    if (beta**2)*P+R==0:
        return 0
    else:
        return (1+beta**2)*((P*R)/((beta**2)*P+R)) 
    
    pass
