import numpy as np

def phi_transform(data: list[float], degree: int) -> list[list[float]]:
    """
    Perform a Phi Transformation to map input features into a higher-dimensional space by generating polynomial features.

    Args:
        data (list[float]): A list of numerical values to transform.
        degree (int): The degree of the polynomial expansion.

    """
    x=[]
    # Your code here
    for i in data:
        l=[]
        for j in range(degree+1):
            l.append(i**j)
        x.append(l)
    return x
        
        
    pass