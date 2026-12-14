import numpy as np

def oddness(value, readings):
    # value: one reading to judge
    # readings: every sensor's reading, value included
    # return how unusual value is (0 = typical)
    readings=np.array(readings)
    median=np.median(np.array(readings))
    print(readings,median)
    gap = np.median(np.abs(np.array(readings) - median))
    return (value-median)/gap
    pass
