def scores(movies, taste):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # taste: how much you like each genre (a numpy array), the same genres in the same order
    # return how much you'll enjoy each movie: one score per movie
    H,L=movies.shape
    likely=[]
    for i in range(H):

        decizie=0
        for j in range(L):
            decizie+=taste[j]*movies[i,j]
        likely.append(decizie)
    return likely


    pass
