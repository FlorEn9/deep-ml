
from collections import Counter

def confusion_matrix(data):
    # Implement the function here
    Tp=0
    Fn=0
    Fp=0
    Tn=0
    for i in data:
        if i[0]==i[1]:
            if i[0]==1:
                Tp+=1
            else:
                Tn+=1
        elif i[0]==1:
            Fn+=1
        elif i[0]==0:
            Fp+=1
    return [[Tp,Fn],[Fp,Tn]]
            
    pass
