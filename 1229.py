# %% ----------------------------------- FUNC1 15 points ------------------------ #
''' func1: 15 points

Define the function func1(nums) that takes a non-empty list of integers as input
and returns an integer: the element whose value deviates most from the average
of the list.

To avoid floating-point rounding errors, measure the deviation of an element x
as abs(x * n - total), where n is len(nums) and total is sum(nums). This value
is proportional to |x - average|. If several elements share the same maximum
deviation, return the smallest value among them.

Do not modify the input list.

Example:
    nums = [10, 20, 30, 40]    # n = 4, total = 100
    # deviations: 60, 20, 20, 60 -> 10 and 40 tie, return the smaller one
    func1(nums) -> 10

    nums = [5, 5, 5, 9]        # n = 4, total = 24
    # deviations: 4, 4, 4, 12 -> return 9
'''
import  math
def func1(nums: list) -> int:
    d={}
    n=len(nums)
    total=sum(nums)
    for x in nums:
        z=x*n-total
        if z>=0:
            ab=z
        else:
            ab=-z
        d.setdefault(x,ab)
    max_value=max(d.values())
    L=[]
    for key,value in d.items():
        if value==max_value:
            L.append(key)
    return min(L)
    pass

print(func1([10, 20, 30, 40]))  # -> 10


# %% ----------------------------------- FUNC2 20 points ------------------------ #
''' func2: 20 points

Define the function func2(L, filename) that takes a list of strings L and the
name of an output file. Organize the strings as follows:

- Modify L IN PLACE: keep only the strings whose length is at least 3 and
  delete all the shorter strings from L, preserving the original order of the
  remaining strings. 
- Group the strings now in L by their first character (case-sensitive).
- Within each group, sort the strings alphabetically and concatenate them
  directly into a single string.
- Order the groups alphabetically by their first character, and format each
  group as "<initial>:<concatenated string>" (for example, "a:antapple").
- Return the list of these formatted strings. Also write them to filename,
  separated by a single space, on one line ending with a newline character.

If no string has length >= 3, L becomes empty, the function returns an empty
list, and an empty file is written.

Example:
    L = ['pear', 'apple', 'plum', 'ant', 'banana', 'berry', 'ox', 'Hi']
    after removing 'ox' and 'Hi' from L in place:
        L = ['pear', 'apple', 'plum', 'ant', 'banana', 'berry']
    group 'a': 'ant', 'apple'    -> 'a:antapple'
    group 'b': 'banana', 'berry' -> 'b:bananaberry'
    group 'p': 'pear', 'plum'    -> 'p:pearplum'
    returns ['a:antapple', 'b:bananaberry', 'p:pearplum']
    file content: a:antapple b:bananaberry p:pearplum

Hint: collect the distinct first characters in a list first, then select the
words belonging to each of them.
'''

def func2(L: list, filename: str) -> list:

    i = 0
    while i < len(L):
        if len(L[i]) < 3:
            del L[i]
        else:
            i += 1

    initials = []
    for word in L:
        if word[0] not in initials:
            initials.append(word[0])
    initials.sort()

    result = []
    for c in initials:
        group = [word for word in L if word[0] == c]
        group.sort()
        result.append(c + ":" + "".join(group))

    with open(filename, "w", encoding="utf8") as f:
        if result:
            f.write(" ".join(result) + "\n")

    return result


    # your code goes here
    pass

#words = ['pear', 'apple', 'plum', 'ant', 'banana', 'berry', 'ox', 'Hi']
#print(func2(words, 'func2/out_1.txt'), words)
# -> (['a:antapple', 'b:bananaberry', 'p:pearplum'], ['pear', 'apple', 'plum', 'ant', 'banana', 'berry'])


# %% ----------------------------------- FUNC3 15 points ------------------------ #
''' func3: 15 points

Define the function func3(words) that takes a list of strings.

For each non-empty string, find the character with the largest Unicode code
value (you may use the ord function). Then concatenate these characters in the
same order as their source strings appear in words, and return the resulting
string. Empty strings are skipped and produce no character. If there is no
non-empty string, return the empty string ''.

Example:
    words = ['cat', 'Zoo', '123', '', 'baby']
    'cat'  -> 't' (116)
    'Zoo'  -> 'o' (111)
    '123'  -> '3' (51)
    ''     -> skipped
    'baby' -> 'y' (121)
    func3(words) -> 'to3y'
'''

def func3(words: list) -> str:
    s=''
    for word in words:
        if word=='':
            continue
        else:
            x=[]
            for letter in word:
                x.append(letter)
            max_l=max(x)
            s+=max_l
    return s


    pass




#print(func3(['cat', 'Zoo', '123', '', 'baby']))  # -> 'to3y'

# %% ----------------------------------- FUNC4 20 points ------------------------ #
''' func4: 20 points

Define the function func4(filename) that takes the name of a text file containing
integers separated by whitespace. The integers may repeat and may be negative.
Read the file with encoding 'utf-8', find the integer(s) with the smallest
frequency (that is, occurring the fewest times in the file), and return a list
of all such integers sorted in increasing order. If the file is empty, return an empty list.

Example:
    If the file contains:   7 7 7 8 8 8 9 9 5 5
    Then 7 and 8 occur 3 times each, while 5 and 9 occur 2 times each.
    The smallest frequency is 2, so func4(filename) -> [5, 9]

Hint: collect the distinct integers in a list first, use the count method of
lists to find each frequency, and determine the minimum frequency; sets and
dictionaries are not needed.
'''

def func4(filename: str) -> list:
    with open(filename, "r", encoding='utf8') as f:
        content = f.read().split()

    nums = [int(x) for x in content]

    distinct = []
    for x in nums:
        if x not in distinct:
            distinct.append(x)

    if not distinct:
        return []

    min_freq = nums.count(distinct[0])
    for x in distinct:
        if nums.count(x) < min_freq:
            min_freq = nums.count(x)

    result = [x for x in distinct if nums.count(x) == min_freq]
    result.sort()
    return result

    pass

#print(func4('func4/in_1.txt'))  # -> [4, 5]


# %% ----------------------------------- FUNC5 30 points ------------------------ #
''' func5: 30 points

Define the function func5(grid) that takes a two-dimensional list of integers
with rows of equal length (at least one row and one column), representing the
crop heights in a rectangular field.

A cell is an "isolated peak" if its value is strictly greater than the values
of all its existing up, down, left and right neighbors. Directions outside the
grid are ignored; in a 1x1 grid the single cell is an isolated peak.
Return the sum of the heights of all isolated peaks, or 0 if there are none.

Examples:
    grid = [[1, 2, 3],
            [4, 9, 5],
            [2, 6, 1]]
    The cell with value 9 has neighbors 2, 4, 5 and 6, all smaller, so it is
    the only isolated peak.
    func5(grid) -> 9

    func5([[5]])             -> 5
    func5([[1, 2], [3, 4]])  -> 4
'''

def func5(grid: list) -> int:
    total = 0
    rows = len(grid)
    cols = len(grid[0])
    for r in range(rows):
        for c in range(cols):
            v = grid[r][c]
            is_peak = True
            # 上
            if r > 0 and grid[r - 1][c] >= v:
                is_peak = False
            # 下
            if r < rows - 1 and grid[r + 1][c] >= v:
                is_peak = False
            # 左
            if c > 0 and grid[r][c - 1] >= v:
                is_peak = False
            # 右
            if c < cols - 1 and grid[r][c + 1] >= v:
                is_peak = False
            if is_peak:
                total += v
    return total


