import torch

def gini_impurity(y: torch.Tensor) -> float:
    """
    Calculate Gini Impurity for a tensor of class labels.

    :param y: 1D Tensor of class labels (integer type)
    :return: Gini Impurity rounded to three decimal places
    """
    sortat=torch.unique(y,sorted=True,return_counts=Tru)
    v=torch.zeros(max(y)+1)
    for i in y:
        v[i]+=1
    gini=0
    for i in v:
        gini+=(i/len(y))**2
    return (1-gini).item()
    pass