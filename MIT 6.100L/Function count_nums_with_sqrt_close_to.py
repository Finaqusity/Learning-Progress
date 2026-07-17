#6.100L P8 
#定义一个函数.这个函数可以求[n-epsilon,n+epsilon]中有多少平方数,需要n-epsilon>0
def count_nums_with_sqrt_close_to (n,epsilon):
    """
    n is an int >2
    epsilon is a positive number <1
    Returns how manty integers have a square root within epsilon of n
    """
    num=0
    for i in range (int((n-epsilon)**2),int((n+epsilon)**2)+1):
        if (n-epsilon)**2<=i<=(n+epsilon)**2:
            num+=1
    return num
n=int(input("an int >2: "))
epsilon=float(input("a positive number <1: "))
print(count_nums_with_sqrt_close_to (n,epsilon))
