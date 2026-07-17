#MIT 6.100L lecture9 
# define a function that can count how many "a"letters and how many "an" letters are in a string.
def char_counts(s):
    '''

    Parameters
    ----------
    s : a string of lowercase chars.

    Returns
    -------
    num_a : the number of "a" letters in s.
    num_an : the number of "an" letters in s.
    
    '''
    num_a=0
    num_an=0
    A="bcdgjkpqtuvwyz"
    AN="aefhilmnorsx"
    for i in s:
        if i in A:
            num_a+=1
        if i in AN:
            num_an+=1
    return(num_a,num_an)

