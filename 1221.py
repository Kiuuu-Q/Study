# %% ----------------------------------- FUNC1 15 points ------------------------- #
''' func1: 15 points
Define the function func1(L) that takes a list of strings as input and
returns a string.
The returned string is the string present in L that has the highest ratio
between the sum of the Unicode values of the characters that compose it 
and the number of characters that compose it. 
In case of strings with the same ratio, the function returns the string 
with the greater length.

You can use the ord function to know the Unicode value of any character.

Example: if L = ['zzz', 'abracadabra', 'apple', 'zzzzz', 'qwertyuiop']
         the function returns the string 'zzzzz'.
'''

def func1(L: list[str]) -> str:
    def rank(A):
        s=0
        for x in A:
            n=ord(x)
            s+=n
        count=len(A)
        ra=s/count
        return ra,count

    return max(L,key=rank)

    pass

# print(func1(['zzz', 'abracadabra', 'apple', 'zzzzz', 'qwertyuiop']))

# %% ----------------------------------- FUNC2 20 points ------------------------- #
''' func2: 20 points
Define the function func2(L, outputfile) that takes as arguments:
- a list of strings
- the name of a file to be written
and returns a list of strings.
The strings in the returned list are obtained by concatenating 
all the strings that have the same length, maintaining the order in the input list.
The returned list is sorted in alphabetical order.
The function must also write the returned words, separated by one space, in the output file.

Example: if L = ['xx', 'asd', 'qwe', 'bb', 'cc', 'fond']
    the function returns the list ['asdqwe', 'fond', 'xxbbcc']
    and writes in the output file the line
asdqwe fond xxbbcc

Hint:
- find first the unique word lengths
- for each lenght concatenate all the words with that lenght
- sort the resulting list of strings
- write the file
'''

def func2(L: list[str], filename: str) -> str:
    lengths=set()
    for x in L:
        lengths.add(len(x))
    res=[]
    for n in lengths:
        s=''
        for x in L:
            if len(x)==n:
                s+=x
        res.append(s)
    res.sort()
    with open(filename,"w",encoding="utf8")as f:
        for x in res:
            f.write(x+" ")
    return res

    pass

# print(func2( ['xx', 'asd', 'qwe', 'bb', 'cc', 'fond'], 'func2/out_1.txt'))

# %% ----------------------------------- FUNC3 15 points ------------------------- #
'''  func3: 15 points

Implement the func3(strList) that:
- takes as input a list of strings
- sort the string values
- computes the sum of the unicode codes of the characters of each string,
obtaining an integer value for each string
- return the list of integers

For example, if strList = ["monkey", "cat", "panda", "alligator"]
the corresponding unicode values are: [659, 312, 516, 959]
that, based on the alphabetical ordering of the initial list, are returned as:
[959, 312, 659, 516]

'''

def func3(strList):
    l=[]
    strList=sorted(strList)
    for x in strList:
        s=0
        for n in x:
            count=ord(n)
            s+=count
        l.append(s)
    return l

    # YOUR CODE HERE
    pass

# strings = ["monkey", "cat", "panda", "alligator"]
# print(func3(strings)) # -> [959, 312, 659, 516]

# %% ----------------------------------- FUNC4 20 points ------------------------- #
''' func4: 20 points
Define the function func4(filename) that takes the name of a file containing words,
separated by whitespace.
Read all the words from the file with encoding 'utf8'.
The function should find all groups of anagrams within these words.
Two words are anagrams if they are equal when their characters are sorted.
Let call this special sorted sequence of letters the word "canonic form".
E.g. the canonic form of 'banana' is 'aaabnn'.

The function should return the list of unique canonic forms, sorted alphabetically.

Example:
If the file contains the words
	listen silent enlist 
	apple 
	banana apple
The function should return [ 'aaabnn', 'aelpp', 'eilnst' ]

In facts: 
- 'eilnst' is the word obtained by sorting the letter for the words 'listen', 'silent' and 'enlist'
- 'aelpp'  is the word obtained by sorting the letter for the word 'apple'
- 'aaabnn' is the word obtained by sorting the letter for the word 'banana'

Hint:
- you can implement the trasformation from word to canonic form as a separate function
'''

def func4(filename):
    res=set()
    with open(filename,"r",encoding="utf8")as f:
        lines=f.readlines()
        for line in lines:
            line=line.strip().split()
            for word in line:
                s=''
                x=[]
                for b in word:
                    x.append(b)
                x.sort()
                for c in x:
                    s+=c
                res.add(s)
    res=sorted(res)
    return res



    # Complete the code here
    pass

# print(func4('func4/in_1.txt')) # ['aadnp', 'aagillort', 'act', 'ekmnoy']

# %% ----------------------------------- FUNC5 30 points ------------------------- #
''' func5: 30 points

Implement the function  func5(M) that takes as argument:
    - M: a 2 dimensional matrix of integers represented as lists of lists

The function returns the result of R + C, where:
    - R is the product of the sums of each row of M;
    - C is the product of the sums of each column of M.

Example:
    Suppose M is:
                [[1, 2, 3, 4],		# sum=10, row 0
                 [5, 6, 7, 8],          # sum=26, row 1
                 [9, 0, 1, 2]]          # sum=12, row 2
# columns:        0  1  2  3
# sums:          15  8 10 14
    then, the sums computed on its rows are 10, 26, 12, and their product is 3120;
    the sums computed on its columns are 15, 8, 11, 14, and their product is 18480;
    so, the function returns 21600.

Hints:
- to access the element at coordinates X,Y of the grid use 
	grid[Y][X]	# (row Y, column X)
- the number of rows is the len of M
- the number of columns is the len of M first row M[0]
'''

def func5(M):
    l=1
    n=1
    for line in M:
        total=0
        for x in line:
            total+=x
        l*=total
    for i in range(len(M[0])):
        t=0
        for lst in M:
            t+=lst[i]
        n*=t
    return (l+n)
    # WRITE HERE YOUR CODE
    pass


###################################################################################
if __name__ == '__main__':
    # Place your tests here
    pass
