import numpy as np
import math
def svd_2x2(A: np.ndarray) -> tuple:
    """
    Compute SVD of a 2x2 matrix.
    
    Args:
        A: 2x2 numpy array
    
    Returns:
        U: 2x2 orthogonal matrix (left singular vectors)
        s: 1D array of singular values
        V: 2x2 matrix (right singular vectors)
    """
    # Your code here
    
    y1=A[1,0]+A[0,1]
    y2=A[1,0]-A[0,1]
    x1=A[0,0]-A[1,1]
    x2=A[0,0]+A[1,1]
    h1=math.sqrt(y1**2+x1**2)
    h2=math.sqrt(y2**2+x2**2)
    t1=(h1+h2)/2
    t2=(abs(h1-h2))/2
    alph1=math.atan2(y1,x1)
    alph2=math.atan2(y2,x2)
    n=(alph2+alph1)/2
    tetha=(alph2-alph1)/2
    U=np.array([[math.cos(n),(-1)*math.sin(n)],[math.sin(n),math.cos(n)]])
    VT=np.array([[math.cos(tetha),(-1)*math.sin(tetha)],[math.sin(tetha),math.cos(tetha)]])
    s=np.array([t1,t2])
    if h2<h1:
        VT[1,:]=VT[1,:]*(-1)
    
    return U,s,VT
    pass