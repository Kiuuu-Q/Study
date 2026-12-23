# %% ----------------------------------- FUNC1 ------------------------- #
'''func1: 20 points
Define the function func1(int_list, bottom, up) that takes as
input a list of integers and two integers and modifies the list by
removing all integers that are not in the range [bottom, up],
extremes included. 
Warning: the original list must be modified at the end of the function.
The function returns the number of elements removed from the list.
Example:
    func1([4, 5, 10, 3, -1, 2], 0, 5) should return the value 2
    and modify the input list to [4, 5, 3, 2].

Hints: 
- slice assignment
- work on a copy
- process the list from the end
'''
def func1(int_list, bottom, up):
    lst=[]
    count=0
    for x in int_list:
        if x in range(bottom,up+1):
            lst.append(x)

            count+=1
    l=len(int_list)
    int_list.clear()
    for x in lst:
        int_list.append(x)
    return l-count



    pass

# l1 = [4, 5, 10, 3, -1, 2]
# print(func1(l1, 0, 5))
# print(l1)


# %% ----------------------------------- FUNC2 ------------------------- #

''' func2: 20 points
Define a function func2(str1, str2) that takes as input two strings
and constructs a new string str3 obtained by selecting for each position
only the characters for which str1 and str2 are equal, 
with no distinction between lowercase and uppercase, 
but always by selecting the character of the shorter string.
Assume one of the two strings is always shorter than the other.
The function returns the string constructed as above.
Example:
    func2('abracadabra', 'ABerrant') should return the string 'ABa'
similar    ^^   ^         ^^   ^
selected                  ||   |     
'''

def func2(str1, str2):
    l1=[]
    l2=[]
    s=''
    for x in str1:
        l1.append(x)
    for y in str2:
        l2.append(y)
    for x,y in zip(l1,l2):
        if x.lower()==y.lower():
            if len(l1)<=len(l2):
                s+=x
            else:
                s+=y
    return s

    pass

# print(func2('abracadabra', 'ABerrant'))
# print(func2('delIberAtIVelY', 'ReproductIvE'))
# %% ----------------------------------- FUNC3 ------------------------- #
"""
Func 3: 20 points — Tabletop: compute the maximum damage received from a monster in a game of Dungeons and Dragons

INPUT:
- list_of_strings: a list of strings describing the dices and if the value should be added (+) or subtracted (-)
  Each string in the list start with '+' or '-' followed by one of the following:
    - an integer (e.g. "3"), that is a constant contribution to the computation
    - or XdY (es. "2d6") con X>=1 e Y>=2 representing X dices, each with Y faces, and that could give a range of possible values

MEANING:
- XdY represent the possible values of throwing X dices with Y faces (numbered from 1 to Y).
- therefore XdY maximum value is X*Y and minimum value is X*1

OUTPUT:
- an integer: the maximum value that we could compute by adding (or subtracting, depending on the sign) each component 

WORKED EXAMPLE (step-by-step):
list_of_strings = [ "+3", "+2d18", "-1d6" ]
maximum contribution of each term:
  +3     -> +3
  +2d18  -> +(2*18) = +36
  -1d6   -> -(1*1) = -1     (we subtract the minimum to keep the total highest)
output: (+3+36-1) = 38
"""
def func3(list_of_strings) -> int:
    total=0
    for item in list_of_strings:
        s=1
        if item[0]=="+":
            item=item.replace("+",' ').replace("d",' ').split()
            for x in item:
                s*=int(x)
            total+=s
        else:

            item=item.replace("-",' ').replace("d",' ').split()
            s=s*(-1)*int(item[0])
            total+=s
    return total




    pass

# list_of_strings = [ "+3", "+2d18", "-1d6" ]
# print(func3(list_of_strings))

#%% ----------------------------------- FUNC4 ------------------------- #
""" func4: 40 points
Define a function func4(input_filename, output_filename, length)
that takes two strings representing two filenames and an integer
as input.
The input_filename file contains words separated by spaces,
tabs, or carriage returns.
The function must create a new text file named output_filename
containing all the words of length 'length' present in the file
input_filename organized by rows.
Each row contains only the words selected from a row of the input file,
separated by only one space and sorted in increasing alphabetic order.
All rows that do not contain at least one selected word are skipped.
The resulting rows are sorted in alphabetic order.
The function must return the number of words of the required length
found in the input file.

Example
If the following three lines are present in the file 'func4_test1.txt'
cat bat rat
Condor baT
cat cAr CAR

the function func4('func4_test1.txt', 'func4_out1.txt', 3) must write
in the file 'func4_out1.txt' the following 3 lines:
baT bat
CAR cAr cat
rat

and return the value 7.

"""

def func4(input_filename, output_filename, length):
    lst=[]
    count=0
    with open(input_filename,"r",encoding="utf8")as f_in:
        lines=f_in.readlines()
        for line in lines:
            l=[]
            line=line.strip().split()
            for word in line:
                if len(word)==length:
                    l.append(word)
                    count+=1
            l=sorted(l)
            if l:
                lst.append(l)
    lst=sorted(lst)
    with open(output_filename,"w",encoding="utf8")as f_out:
        for line in lst:
            for word in line:
                f_out.write(str(word)+" ")
            f_out.write("\n")
    return count

    pass
