def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # return the salary of a typical person
    s = list(sorted(salaries))
    if len(s) % 2 == 0:
        return (s[len(s) // 2] + s[len(s) // 2 - 1]) / 2
    else:
        return s[len(s) // 2]
