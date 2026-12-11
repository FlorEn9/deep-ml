def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # return the salary of a typical person
    return (sum(salaries)-max(salaries)-min(salaries))/(len(salaries)-2)
    pass
