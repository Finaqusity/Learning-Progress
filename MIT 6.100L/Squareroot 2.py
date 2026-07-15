square=float(input("a non-negative number: "))
times=0
if square>=0:
    #牛顿法初值猜测
    if square < 2:
        guess = square
    else:
        int_square=int(square)
        guess = 1 << ((int_square.bit_length() - 1) // 2)  #这一步修改来自KIMI
        #牛顿法迭代
    while abs(guess**2-square)>=2**(-30):
        guess=guess-(guess**2-square)/(2*guess)
        times=times+1
        if times>=40:
            break
        print(guess)
    print(f"{guess} is roughly the square root of {square}.")
    print(f"This algorithm took {times} steps.")
else:
    print("This number doesn't have a real square root.")



