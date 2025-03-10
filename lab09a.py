def playGame(host):
    low = host.getMinValue()
    high = host.getMaxValue()
    while high >= low:
        mid = (high + low) // 2
        guess = host.guess(mid)
        if guess == "Correct":
            return mid
        elif guess == "Lower":
            high = mid - 1
        elif guess == "Higher":
            low = mid + 1
    return -1