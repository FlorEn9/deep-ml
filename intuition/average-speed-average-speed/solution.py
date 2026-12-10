def average_speed(speeds):
    # speeds: one per leg, in km/h; every leg is the same distance
    # return one speed for the whole trip
    timp=sum(1/s for s in speeds)
    return len(speeds)/timp



    pass
