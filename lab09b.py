def stringScore(string):
    score = 0
    for char in string:
        score += ord(char)
    return score

def stringHighScore(string, token = " "):
    stringList = string.split(token)
    subStringScores = []
    greatestIndex = 0
    for substring in stringList:
        subStringScores.append(stringScore(substring))
    greatest = subStringScores[0]
    for i in range(1, len(subStringScores)):
        if subStringScores[i] > greatest:
            greatest = subStringScores[i]
            greatestIndex = i
    return stringList[greatestIndex]
    