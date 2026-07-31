#MIT 6.100L lecture 8
def apply (criteria,n):
    '''
    SUMMARY.

    Parameters
    ----------
    criteria : a function that takes in a number and returns a bool.
    n : an int.

    Returns
    -------
    how many ints from 0 to n(inclusive) matchs criteria 
    '''
    num=0
    for i in range(0,n+1):
        if criteria(i)==True:
            num+=1
    return num
print(type((1,2,3)))
    
