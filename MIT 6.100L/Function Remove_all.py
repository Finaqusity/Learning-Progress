#MIT6.100L lecture11
def remove_all(L,e):
    '''
    L : a list
    e : a common variable
    ---
    mutate L to remove all the elements in L that are equal to e
    ---
    return : None
    '''
    Lcopy=L[:]
    L.clear()
    for i in Lcopy:
        if i != e:
            L.append(i)
    return None
L=[1,2,3,4,5,6,7,8,9,10,1,2,3,4,5,6,7,8,9,10]
e=3
remove_all(L,e)
print(L)
