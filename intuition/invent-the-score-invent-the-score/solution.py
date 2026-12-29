import numpy as np

def similarity(search, doc):
    # search: what someone typed, doc: a document
    # both count words: [cat, dog, fish]
    # "cat cat fish" -> np.array([2., 0., 1.])
    # Return one number. Higher means more similar.
    
    return sum(search*doc)/(np.sqrt(sum(search*search))*np.sqrt(sum(doc*doc)))
    pass
