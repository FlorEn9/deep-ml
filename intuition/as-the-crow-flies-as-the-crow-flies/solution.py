def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    s=0
    r=0
    x=0
    for i in range(len(a)):
        x=x+(a[i]-b[i])**2
    return x**0.5
    pass
