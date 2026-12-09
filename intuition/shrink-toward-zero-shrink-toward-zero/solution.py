def careful_slope(xs, ys, caution):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # caution >= 0: how much to distrust a slope built on little evidence
    # return the slope of the line y = slope * x
    m=0
    n=0
    for i in range(len(xs)):
        m+=xs[i]*ys[i]
        n+=xs[i]**2
    if n==0:
        return m/caution
    return (m/(n+caution))

    pass
