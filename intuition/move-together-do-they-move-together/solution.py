import numpy as np
def together(xs, ys):
    # xs, ys: two lists of the same length, e.g. hours studied and test scores
    # return one number: how much they move together
    mx=0
    my=0
    mxy=0
    for i in range(len(xs)):
        mx+=xs[i]
        my+=ys[i]
        mxy+=xs[i]*ys[i]
        
    mx=mx/len(xs)
    my=my/len(ys)
    mxy=mxy/len(ys)
    xi=0
    yi=0
    for i in range(len(xs)):
        xi+=(xs[i]-mx)**2
        yi+=(ys[i]-my)**2
    xi=np.sqrt(xi/len(xs))
    yi=np.sqrt(yi/len(ys))  
    return (mxy-mx*my)/(xi*yi)
    

    pass
