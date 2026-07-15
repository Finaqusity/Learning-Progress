square=float(input("a non-negative number: "))
times=0
epsilon=2**(-30)
if square>=0:
    if square>=1:
        low,high=1,square
    else:
        low,high=0,1
    while abs(high - low) >= epsilon:
        mid = (low + high) / 2
        if mid * mid > square:
            high = mid
        else:
            low = mid
            times+=1
    guess=mid
    print(f"{guess} is roughly the square root of {square}.")
    print(f"This algorithm took {times} steps.")

else:
    print("This number doesn't have a real square root.")
