# %% ----------------------------------- FUNC.1 ----------------------------------- #
"""
Func 1: 15 marks
Define the function func1(L) that gets a list of dictionaries made of
int:int key-values. The function must return the dictionary with the highest
sum of its keys, in case of tie, with the smaller sum of its values and,
in case of tie, the one that occurs earlier in the list.

Examples:
    func1([{0:4}, {2:2}, {3:1, 2:5}]) returns {3:1, 2:5}
    func1([{-1:4, 5:2}, {4:2}, {3:1, 1:5}]) returns {4:2}
    func1([{-1:4, 5:2}, {4:6}, {3:1, 1:5}]) returns {-1:4, 5:2}
    func1([{-1:4, 5:2, 0:15}, {4:6, 0:16}, {3:1, 1:5, 0:3}]) returns {3: 1, 1: 5, 0: 3}
    func1([{-1:4, 5:2, 0:2}, {4:6, 0:16}, {3:1, 1:5, 0:3}]) returns {-1:4, 5:2, 0:2}
"""
def func1(L):
    best_d=L[0]
    key=sum(L[0].keys())
    value=sum(L[0].values())
    for d in L:
        if sum(d.keys())>key or (sum(d.keys())==key and sum(d.values())<value):
            best_d=d
            key=sum(d.keys())
            value=sum(d.values())
    return best_d
    ## Your code here
    pass
    

# print(func1([{0:4}, {2:2}, {3:1, 2:5}]))

# %% ----------------------------------- FUNC.2 ---------------------------------- #
"""
Func 2: 15 marks

Given a message containing tags like [style:s_name]text[/style],
replace the tags with the styles present in the styles dictionary.

Example:
message: "Welcome to the [style:s1]jungle[/style:s1], the [style:s2]lion[/style:s2] said."
styles: {'s1': 'textit', 's2': 'b'}
Result: "Welcome to the <textit>jungle</textit>, the <b>lion</b> said."

NOTE: you cannot use the re library!
"""
def func2(message: str, styles: dict) -> str:
    for key,value in styles.items():
        message=message.replace(f"[style:{key}]",f"<{value}>")
        message=message.replace(f"[/style:{key}]",f"</{value}>")
    return message

    pass

# print(func2("Welcome to the [style:s1]jungle[/style:s1], the [style:s2]lion[/style:s2] said.", {'s1': 'textit', 's2': 'b'}))
# print(func2("I am s1, who are [style:s1]you[/style:s1]?", {'s1': 'textit', 's2': 'b'}))
# print(func2("w1[style:w2]w1[/style:w2][style:w1]w3[/style:w1]w4", {'w1': 'W1', 'w2': 'W2'}))

# %% ----------------------------------- FUNC.3 ---------------------------------- #
"""
Func 3: 20 marks
Define the function func3(inputfile)
that takes as input a string pointing to a text file.

The function opens the text files and looks for
sequences of any number of consecutive identical characters.
Characters can be alphabetical, numerical, punctuation, special
symbols, spaces, etc.
Sequences of spaces cannot span multiple lines.
That is, a sequence of consecutive identical characters will interrupt
when a newline character is reached.
The function returns the longest sequence of consecutive
identical characters found in the file.

Example:
for input 'txt/in_01.txt' the function returns  hhhhhhhhhhhhhhhhhhhhhhhhhh

"""


def func3(inputfile):
    max_count=0
    m=''
    with open(inputfile,"r",encoding="utf8")as f:
        lines=f.readlines()
        for line in lines:
            line=line.rstrip("\r\n")
            count=1
            for i in range(1,len(line)):
                if line[i]==line[i-1]:
                    count+=1
                else:
                    count=1
                if count>max_count:
                    max_count=count
                    m=line[i]
    return max_count*m


    pass
# %% -------------------------------- FUNC.4 -------------------------------- #
"""
Func 4: 25 marks

Define the function func4(input_filepath, output_filename) that takes as arguments
two file paths:
  - The file `input_filepath` contains a sequence of words, i.e., strings 
    separated by spaces, tabs, or newlines.
  - The file `output_filename` indicates where to save a new text file, 
    whose content is specified below.

The output file must contain all the words present in `input_filepath`, 
organized into lines as follows.

The lines in the output file are arranged considering the initial letter
of the found words, in descending, case-insensitive alphabetical order.
Within each line, the words
  - have the same initial letter, regardless of case;
  - are separated by a space;
  - are ordered by descending length and, in case of a tie, in case-insensitive
    alphabetical order; if none of those criteria apply, 
    they must be arranged in case-sensitive alphabetic order 
    (i.e., case differences are considered only as a last resort).

The function must return the number of lines written in the file `output_filename`.

Example:
  The file 'func4/func4_test1.txt' contains the following two lines:
cat bat    rat
Condor baT
  The invocation of func4('func4/func4_test1.txt', 'func4/func4_out1.txt')
  should write the following three lines in the file 'func4/func4_out1.txt' 
  and return the value 3:
rat
cat Condor
baT bat
"""
def func4(input_filename, output_filename):
    lst=[]
    d={}
    L=[]
    with open(input_filename,"r",encoding="utf8")as f_in:
        lines=f_in.readlines()
        for line in lines:
            line=line.strip().split()
            for word in line:
                lst.append(word)
    for w in lst:
        first=w[0]
        d.setdefault(first,[]).append(w)

    def nocase_lex(string):
        return string.casefold(), string
    d=sorted(d,reverse=True)
    for l in d:
        l=sorted(l,reverse=True,key=nocase_lex)
        L.append(l)
    count=0
    with open(output_filename,"w",encoding="utf8")as f_out:
        for x in L:
            for c in x:
                f_out.write(c+" ")
            f_out.write("\n")
            count+=1
    return count




    pass



# print(func4('func4/func4_test1.txt', 'func4/func4_out1.txt'))
# print(func4('func4/func4_test2.txt', 'func4/func4_out2.txt'))
# print(func4('func4/func4_test3.txt', 'func4/func4_out3.txt'))

# %% ----------------------------------- FUNC.5 ---------------------------------- #
"""
Func 5: 25 marks
Implement the function func5(events_data, sales_log_path, report_path) which processes
ticket sales for multiple events and generates a summary, where:

    - events_data: is a list of lists; each inner list represents an event and contains:
        - event_id: a unique string (e.g., "E1")
        - event_name: the name of the event
        - category_prices: a list of floats where each index represents a ticket category price
           (e.g., [50.0, 75.0, 120.0])

    - sales_log_path: is a string path to a text file; each line in this file follows the format:
       - event_id:category_index:quantity_sold
         (example: E1:2:5 means 5 tickets of category 2 were sold for event E1)
       - if an event in events_data has no sales in the log file, its total revenue is 0.0
       - if an event_id in the file does not exist in events_data, ignore that line
    
    - report_path: is a string path where the function must save the final summary;
      each line must be in the form:
           event_name: total_revenue
           (use the function round to round revenue to max 1 decimal place)
      events must appear in the report file in the same order they appear in events_data

Example: func5(events_data, "func5/sales01.txt", "func5/report01.txt")

events_data = [
    ["E1", "Rock Concert", [40.0, 80.0]],
    ["E2", "Tech Talk", [15.0, 30.0, 50.0]],
    ["E3", "Movie Night", [10.0]]
]

the input file func3/sales01.txt contains:
E1:1:10
E2:0:5
E1:0:2
E2:2:2

the output file func5/report01.txt will contain:
Rock Concert: 880.0
Tech Talk: 175.0
Movie Night: 0

because:
    Rock Concert (E1): (10 * 80.0) + (2 * 40.0) = 880.0
    Tech Talk (E2): (5 * 15.0) + (2 * 50.0) = 175.0
    Movie Night (E3): 0 (No sales found)
    
and the function returns: 1055.0

"""


def func5(events_data, sales_log_path, report_path):
    pass
