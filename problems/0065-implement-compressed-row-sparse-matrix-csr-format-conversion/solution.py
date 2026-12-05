import numpy as np

def compressed_row_sparse_matrix(dense_matrix):
    """
    Convert a dense matrix to its Compressed Row Sparse (CSR) representation.

    :param dense_matrix: 2D list representing a dense matrix
    :return: A tuple containing (values array, column indices array, row pointer array)
    """
    dense_matrix=np.array(dense_matrix)
    l=[]
    x=[]
    n=[]
    n.append(0)
    nr=0
    for i in range(dense_matrix.shape[0]):
        
        for j in range(dense_matrix.shape[1]):
            if dense_matrix[i,j]!=0:
                l.append(dense_matrix[i,j])
                x.append(j)
                nr+=1
        n.append(nr)    
    return(l,x,n)

    

    pass
