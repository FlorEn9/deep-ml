import numpy as np
def spread(values):
    # values: a list of numbers
    # return how spread out they are (0 if all the same)
    m=sum(values)/len(values)

    
    s=0
    for i in values:
        s+=(i-m)**2
        
            
    
        
    s=s/len(values)
    s=np.sqrt(s)
        
        
            
    
        
    return s
    pass
