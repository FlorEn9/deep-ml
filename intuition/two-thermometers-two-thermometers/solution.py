def best_guess(readings, wobbles):
    # readings: what each thermometer says, in degrees
    # wobbles: how much each one typically misses by
    # return one best estimate of the temperature
    s=0
    p=0
    for i in range(len(readings)):
        s+=readings[i]*(1/wobbles[i])**2
        p+=(1/wobbles[i])**2
    return s/p
    pass
