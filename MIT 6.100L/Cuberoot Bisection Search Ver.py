cube=float(input("input a real number: "))
epsilon=2**(-32)
test=False
times=0
if cube<0:
    cube=-cube
    test=True
if cube<1:
    low,high=0,1
else:
    low,high=1,cube
mid=0
while abs(mid**3-cube)>=epsilon:
    mid=(low+high)/2
    if mid**3>cube:
        high=mid
    else:
        low=mid
    times+=1
    print(mid)
    if times>=40:
        break
if test==True:
    mid=-mid
print(f"{mid} is the cube root of {cube}.")
print(f"This algorithm took {times} steps.")
# 这个算法在0附近的收敛性很差,但0处不进入While循环所以还说得过去