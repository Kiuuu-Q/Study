# %% ----------------------------------- FUNC1 ------------------------- #
'''func1: 20 marks
Define the function func1(numbers, k, outputfilename) that receives:
- numbers: a list of integers
- k: an integer
- outputfilename: the name of an output file

Build a new list transformed as follows, for each integer x in numbers:
- if x is even, append x // 2
- if x is odd, append x * 2 + 1

Sort transformed in ascending order. The sorting must be stable:
if two values are equal, they keep their original relative order.

Write the sorted list to outputfilename on one line, with values separated
by a single space and ending with a newline character.
If transformed is empty, write an empty line.

Return the number of values in transformed that are strictly greater than k.

Example:
    func1([3, 10, 7, 2, 9], 5, 'func1/out01.txt')
transformed is [7, 5, 15, 1, 19].
After sorting, the written line is:
    1 5 7 15 19
The function returns 3, because 7, 15 and 19 are greater than 5.
'''
def func1(numbers, k, outputfilename):
    lst=[]
    count=0
    for x in numbers:
        if x%2==0:
            y=x//2
        else:
            y=x*2+1
        lst.append(y)
    for num in lst:
        if num>k:
            count+=1
    lst=sorted(lst)
    with open(outputfilename, "w",encoding="utf8")as f:
        if not lst:
            f.write("\n")
        else:
            for x in lst:
                f.write(str(x)+" ")
    return count


    pass

# print(func1([3, 10, 7, 2, 9], 5, 'func1/out01.txt'))


# %% ----------------------------------- FUNC2 ------------------------- #
'''func2: 20 marks
Define the function func2(filename) that receives the name of a file.
The file contains words separated by spaces, commas, and semicolons.

A word is valid if all the following conditions hold:
1. it contains only letters;
2. its length is at least 5;
3. it contains at least two different vowel letters among a, e, i, o, u,
   ignoring case.

Among all valid words, return the one that is smallest in alphabetical
order, ignoring case.
If two valid words are equal ignoring case, return the one that appears
first in the file.
Return the original word exactly as it appears in the file.
If no valid word exists, return an empty string.

Example:
    If func2/in01.txt contains:
        Audio, queue; eerie
        banana, education, idea
    the function returns "Audio".
'''
def func2(filename):
    l=''
    lst=[]
    with open(filename, "r",encoding="utf8")as f:
        lines=f.readlines()
        for line in lines:
            line=line.replace(";"," ").replace(","," ").split()
            for word in line:
                count=0
                for letter in word:
                    if letter.lower() in "aeiou":
                        count+=1
                        l=letter
                        break
                if count==1:
                    for letter in word:
                        if letter.lower()!=l.lower() and letter.lower() in "aeiou":
                            count+=1
                if count>=2 and len(word)>=5:
                    lst.append(word)
    def paixu(s):
        return s.casefold(),s
    lst=sorted(lst,key=paixu)
    if not lst:
        return ""
    else:
        return lst[0]

    ## Write your code here
    pass

# print(func2('func2/in01.txt'))


# %% ----------------------------------- FUNC3 ------------------------- #
'''func3: 20 marks
Define the function func3(words, shifts) that receives two lists:
- words: a list of strings
- shifts: a list of integers
The two lists have the same length.

For each word and the corresponding integer k in shifts:
- if k > 0, convert all letters of the word to uppercase;
- if k < 0, convert all letters of the word to lowercase;
- if k == 0, leave the word unchanged.

Put all resulting strings into a new list.
Sort this new list by string length from longest to shortest.
The sorting must be stable.

Return the string obtained by concatenating all strings in the sorted list.

Example:
    func3(["abc", "DeF", "gh"], [1, -1, 0])
returns "ABCdefgh".
'''
def func3(words, shifts):
    lst=[]
    strr=''
    for string,num in zip(words,shifts):
        s=''
        if num>0:
            for x in string:
                s+=x.upper()
        elif num<0:
            for x in string:
                s+=x.lower()
        else:
            for x in string:
                s+=x
        lst.append(s)
    def paixu(s):
        return len(s)
    lst=sorted(lst,key=paixu,reverse=True)
    for c in lst:
        strr+=c
    return strr

    ## Write your code here
    pass

# print(func3(["abc", "DeF", "gh"], [1, -1, 0]))


# %% ----------------------------------- FUNC4 ------------------------- #
'''func4: 40 marks
Define the function func4(inputfilename, outputfilename) that receives
two file names.

The input file contains several lines. Each line contains numbers
(integers or floats) separated by commas, semicolons, or spaces.

For each line of the input file:
1. Extract all numbers in that line.
2. Compute the average of these numbers. If the line contains no numbers,
   the average is 0.
3. Count how many numbers in the line are strictly greater than the average.
4. Write to outputfilename, on the corresponding line, the average with
   exactly two decimal digits, followed by one space, followed by the count
   of numbers strictly greater than the average.
   Example format: 8.75 2

If a line contains no numbers, write "0.00 0" for that line.

The function must return the line number (starting from 1) that has the
largest count of numbers strictly greater than the average.
If several lines have the same largest count, return the smallest such
line number. If the input file is empty, return 0.

Example:
    If func4/in01.txt contains:
        10, 2; 8 15
        -3; -1, 5
        0, 0, 0
    The output file func4/out01.txt contains:
        8.75 2
        0.33 1
        0.00 0
    The function returns 1.
'''
def func4(inputfilename, outputfilename):
    with open(inputfilename, "r",encoding="utf8")as f_in,\
            open(outputfilename,"w",encoding="utf8")as f_out:
        maxx=0
        max_line=0
        lines=f_in.readlines()
        for i,line in enumerate(lines,1):
            l=[]
            m=0
            count=0
            line=line.replace(";",'  ').replace(",","  ").strip().split()

            for num in line:
                    m+=float(num)
            if len(line)==0:
                l.append("0.00")
                avg=0
            else:
                avg=m/len(line)
                l.append(f"{avg:.2f}") ###############⚠️

            for x in line:
                if float(x)>avg:
                    count+=1
            l.append(count)
            for x in l:
                f_out.write(str(x)+" ")
            f_out.write("\n")
            if count>maxx:
                maxx=count
                max_line=i

    return max_line


    ## Write your code here
    pass
