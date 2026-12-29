import numpy as np
def calculate_brightness(img):
    # Write your code here
    
    sum=0
    
    n=0
    if len(img)==0 :
        return -1
    for i in range(len(img)):
        if len(img[0])!=len(img[i]):
            return -1
    img=np.array(img)
    for i in range(img.shape[0]):
        
        for j in range(img.shape[1]):
            if img[i,j]>255 or img[i,j]<0:
                return -1

            sum+=img[i,j]
            n+=1
    return sum/n 
    pass
