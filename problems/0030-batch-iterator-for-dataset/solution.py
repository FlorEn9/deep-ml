import numpy as np

def batch_iterator(X, y=None, batch_size=64):
    # Your code here
    batch=[]
    m,n=X.shape
    c=0
    l=[]
    if y is None:
        for i in range(0,m,batch_size):
            batch.append(X[i:i+batch_size])

    else:
        for i in range(0,m,batch_size):
            if i+batch_size>m:
                batch.append([X[i:m],y[i:m]])
            else:batch.append([X[i:i+batch_size],y[i:i+batch_size]])
            
            l=[]
        
    return batch



    pass