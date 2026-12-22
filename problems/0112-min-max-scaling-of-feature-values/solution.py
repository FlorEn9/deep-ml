import numpy as np
def min_max(x: list[float]) -> list[float]:
    """
    Perform Min-Max normalization to scale values to [0, 1].
    
    Args:
        x: A list of numerical values
    
    Returns:
        A new list with values normalized to [0, 1]
    """
    # Your code here
    x=np.array(x)
    if(max(x)==min(x)):
        return np.zeros(len(x))
    return (x-min(x))/(max(x)-min(x))
    pass