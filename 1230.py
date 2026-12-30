# %% ----------------------------------- FUNC1 15 points ------------------------- #
''' func1: 15 points
Define the function func1(inputfile) that takes as input a string indicating
the path to a text file and returns a list of strings. The function opens the
text file and extracts all words, converting them all to lowercase. The
function returns a list of unique words found in the text file,
sorted by decreasing length and, in case of a tie, in alphabetical order.
Words are stored in the input file as sequences of characters
(alphabetical and non-alphabetical) separated by any number of
spaces, tabs or newlines.

Example:
if file_in points to 'func1/in_01.txt', the function returns
expected = ['condor', 'bat', 'car', 'cat',  'rat']

'''
def func1(inputfile):
    lst=[]
    with open(inputfile,"r",encoding="utf8")as f:
        words=f.read().strip().split()
        for word in words:
            for w in words:
                if w==word:
                    pass
                else:
                    word=word.lower()
                    lst.append(word)
    lst=list(set(lst))
    def paixu(string):
        return -len(string),string
    lst=sorted(lst,key=paixu)
    return lst


    # your code here 
    pass

# %% ----------------------------------- FUNC2 20 points ------------------------- #
''' func2: 20 points
Write a function func2(inputfilename, outputfilename) that receives as input
- inputfilename: a string representing the pathname of a text file,
- outputfilename: a string representing the pathname of a text file.

The function returns a dictionary where:
- the keys are the characters found in inputfilename, excluding spaces,
  tabs ('\t') and newlines ('\n');
- the corresponding values are the number of occurrences of the key in
  inputfilename.

Moreover, the function must write in each line of outputfilename one
of the characters found in inputfilename, followed by
a space and the number of its occurrences.
The characters must be written in alphabetical order, one line each.

Example, if the content of inputfilname is:
cat tacos
coast toast

func2(inputfilename, outputfilename) must return the dictionary
{'c': 3, 'a': 4, 't': 5, 'o': 3, 's': 3}
and write the following in outputfilename:
a 4
c 3
o 3
s 3
t 5
'''

def func2(inputfilename, outputfilename):
    with open(inputfilename, "r", encoding="utf8") as f_in:
        text = f_in.read().replace("\n", '').replace("\t", '').replace(" ", '')

    d = {}
    for ch in text:
        d[ch] = d.get(ch, 0) + 1

    with open(outputfilename, "w", encoding="utf8") as f_out:
        for ch in sorted(d):
            f_out.write(ch + " " + str(d[ch]) + "\n")

    return d



    pass

# %% ----------------------------------- FUNC3 15 points ------------------------- #
''' func3: 20 points

Write the func3(inputfile) function that gets as input the path to a text file.
Each non-empty line in the file contains a string with the following format:
      name,quantity
  where:
    - name is a string WITHOUT commas
    - quantity is an integer (may be negative)
Spaces, empty lines or lines consisting only of spaces should be ignored.

The funciont must return a dictionary {name: total_sum} that sums all
quantities with the same name.

WORKED EXAMPLE (step-by-step):
File contents:
  apples,2
  pears,3
  apples,-1

Calculation:
  apples: 2 + (-1) = 1
  pears: 3
Output: {'apples': 1, 'pears': 3}

'''

def func3(inputfile):
    d={}
    with open(inputfile,"r",encoding="utf8")as f:
        lines=f.readlines()
        for line in lines:
            line=line.replace(","," ").strip().split()
            if not line:
                continue
            d[line[0]]=d.get(line[0],0)+int(line[1])

    return d
    # YOUR CODE HERE
    pass

# %% ----------------------------------- FUNC4 20 points ------------------------- #
''' func4: 15 points
Write a function func3 that gets as input a list of lists and returns a
dictionary where the keys are all the elements found in all the nested
lists and the corresponding values are the number of lists in which that
key can be found.

For example: if list_of_lists= [["a", "b"], ["b", "c"], ["b", "c", "c"]]
the function must return  {"a": 1, "b": 3, "c": 2}
'''
def func4(list_of_lists):
    l=[]
    for lst in list_of_lists:
        for x in set(lst):
            l.append(x)
    d={}
    for y in l:
        d[y]=d.get(y,0)+1
    return d

    # your code here 
    pass

# %% ----------------------------------- FUNC5 30 points ------------------------- #
''' func5: 30 points

Implement the function  func5(L, inputfile, outputfile) that takes as argument:
    - L: a list of pairs (tuples) with two integers
    - inputfile: a string representing a filename
    - outputfile: a string representing a filename

The file named inputfile contains several lines with several words separated
by one or more spaces, commas or tabs.
Each tuple in L contains two integers (l, w) representing a line and a word,
respectively, starting counting from 1.
The function must write in a new file named outputfile the sequence of the
words identified by the list of tuples in L, in the same order, separated by
a whitespace.
The function must return the number of words written in outputfile with the
maximum length.

For example, if the words written are "The four cats have got five mice", the
function must return 5, since the maximum length of the written words is 4
and the words with such a length are 5 (four, cats, have, five, mice).
'''

def func5(L, inputfile, outputfile):
    with open(inputfile, "r", encoding="utf8") as f_in:
        lines = f_in.readlines()

    # 每行分割成词列表
    rows = []
    for line in lines:
        rows.append(line.replace(",", " ").replace("\t", " ").split())

    # 按坐标取词
    selected = []
    for (l, w) in L:
        selected.append(rows[l - 1][w - 1])

    # 写文件
    with open(outputfile, "w", encoding="utf8") as f_out:
        f_out.write(" ".join(selected))

    # 统计最大长度词的个数
    if not selected:
        return 0
    max_len = max(len(word) for word in selected)
    return sum(1 for word in selected if len(word) == max_len)
