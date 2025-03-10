def totalCalories(proteins=0, carbohydrates=0, fats=0):
    if (type(proteins) != int and type(proteins) != float) or proteins < 0:
        proteins = 0
    if (type(carbohydrates) != int and type(carbohydrates) != float) or carbohydrates < 0:
        carbohydrates = 0
    if (type(fats) != int and type(fats) != float) or fats < 0:
        fats = 0

    return proteins * 4.0 + carbohydrates * 4.0 + fats * 9.0