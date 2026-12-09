def best_slope(xs, ys):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # return the slope of the line y = slope * x that fits them best
    m=0
    n=0
    for i in range(len(xs)):
        m+=ys[i]*xs[i]
        n+=xs[i]**2
    m=m/n
    return m



    pass
