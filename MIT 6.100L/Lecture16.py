#MIT 6.100L lec 16
# a recursive function to test if e is in L's sub lists
def in_list_of_list(L,e):
    '''
    L : a list containing lists of ints
    e : an int
    ---
    return : if e is in L's sub lists
    '''
    if len(L)==0:
        return False
    else:
        return e in L[0] or in_list_of_list(L[1:], e)

L=[[4,5,6],[1,2,3]]
print(in_list_of_list(L, 1))