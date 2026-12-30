# %% ----------------------------------- FUNC1 ------------------------- #
'''func1: 15 marks
Define the function func1(records) that receives a list of dictionaries.
Each dictionary maps integers to integers.

Every dictionary represents a "resource allocation" record where:
- each key is a resource ID (int),
- each value is an allocation amount (int).

Select the "most suspicious" record using the following rules, in order:
1. the record whose SUM OF KEYS is the highest;
2. if there is a tie, the record whose SUM OF VALUES is the lowest;
3. if there is still a tie, the record that appears EARLIER in the list.

Return the selected dictionary.
If records is empty, return None.

Example:
    func1([{0: 4}, {2: 2}, {3: 1, 2: 5}]) returns {3: 1, 2: 5}
    func1([{-1: 4, 5: 2}, {4: 2}, {3: 1, 1: 5}]) returns {4: 2}
    func1([{-1: 4, 5: 2}, {4: 6}, {3: 1, 1: 5}]) returns {-1: 4, 5: 2}
'''
def func1(records):
    def paixu(d):
        total=sum(d.values())
        s=sum(d.keys())
        return s,-total
    records=sorted(records,key=paixu,reverse=True)
    if not records:
        return None
    else:
        return records[0]

    ## Write your code here
    pass

# print(func1([{0: 4}, {2: 2}, {3: 1, 2: 5}]))


# %% ----------------------------------- FUNC2 ------------------------- #
'''func2: 15 marks
Define the function func2(message, variables) that receives:
- message: a template string (may contain $variable placeholders)
- variables: a dictionary mapping variable names to their values
  (values are converted to string when substituted)

Replace every placeholder of the form $name, where name is a valid
identifier (starts with a letter or an underscore, followed by zero or
more letters, digits, or underscores), with the corresponding value
from variables (converted to string).
If the name is NOT in variables, keep the original text unchanged
(including the leading $).
If a $ is NOT followed by a valid identifier start, keep the $ unchanged.

You are NOT allowed to use the re (regular expressions) library.

Example:
    func2("Hi $name, welcome to $place!",
          {"name": "Alice", "place": "Paris"})
    -> "Hi Alice, welcome to Paris!"

    func2("Price: $100, code: $x", {"x": "XYZ"})
    -> "Price: $100, code: XYZ"
'''
def func2(message, variables):
    for key,value in variables.items():
        message=message.replace(f"${key}",f"{value}")
    return message
    ## Write your code here
    pass

# print(func2("Hi $name, welcome to $place!", {"name": "Alice", "place": "Paris"}))


# %% ----------------------------------- FUNC3 ------------------------- #
'''func3: 20 marks
Define the function func3(log_path) that receives a path to a server
log file.

Each line of the file (if not empty) has the form:
    timestamp LEVEL message
where:
- timestamp is a non-space string;
- LEVEL is one of: INFO, WARN, ERROR;
- message is the rest of the line.

Lines that do not have at least two whitespace-separated tokens, or
whose second token is not one of the three valid LEVEL values, must be
ignored.

Count how many times each valid LEVEL appears and return a tuple
(level, count) where:
- level is the one with the highest count;
- if there is a tie, choose the one that is smallest in alphabetical
  order among the tied levels.

If the file is empty (or contains no valid lines), return ("", 0).

Example:
    If func3/in01.txt contains:
        2024-01-01 INFO starting
        2024-01-01 WARN slow
        2024-01-01 ERROR crash
        2024-01-01 INFO resuming
        2024-01-01 INFO done
    func3('func3/in01.txt') returns ("INFO", 3)
'''
def func3(log_path):
    with open(log_path,"r",encoding="utf8")as f:
        d={}
        lines=f.readlines()
        for line in lines:
            line=line.strip().split()
            d[line[1]]=d.get(line[1],0)+1
    if not lines:

        return ("", 0)
    else:
        m=max(d.values())
        l=[]
        for key,value in d.items():
            if value==m:
                l.append(key)

        else:
            return (min(l),d[min(l)])




    ## Write your code here
    pass

# print(func3('func3/in01.txt'))


# %% ----------------------------------- FUNC4 ------------------------- #
'''func4: 20 marks
Define the function func4(inputfilename, outputfilename) that receives
two file names.

The input file contains employee records. Each non-empty line has the
form:
    name,dept,salary
where name and dept are strings without commas and salary is an integer.
Lines that do not follow this format (e.g. wrong number of fields or
non-integer salary) must be ignored.

The function must write a report to outputfilename with the following
structure:
- employees are grouped by department;
- departments are listed in ascending alphabetical order;
- each department starts with the line "[dept]";
- within a department, employees are sorted by:
    - salary in DESCENDING order;
    - name in ASCENDING alphabetical order (tie-breaker).
  For each employee, write a line "name salary".

You MUST use sorted() with a key argument, and the key function MUST be
defined with def (not with lambda).

Return the number of distinct departments written to the file.
If the input file has no valid records, write an empty file and return 0.

Example:
    If func4/in01.txt contains:
        Alice,Engineering,80000
        Bob,Engineering,90000
        Carol,Marketing,70000
    func4('func4/in01.txt', 'func4/out01.txt') returns 2 and writes:
        [Engineering]
        Bob 90000
        Alice 80000
        [Marketing]
        Carol 70000
'''
def func4(inputfilename, outputfilename):
    d = {}
    with open(inputfilename, "r", encoding='utf8') as f_in:
        for line in f_in:
            parts = line.replace(",", " ").split()
            if len(parts) != 3:
                continue
            name, dept, salary = parts
            try:
                salary = int(salary)
            except ValueError:
                continue
            d.setdefault(dept, []).append((name, salary))

    def sort_key(emp):
        return (-emp[1], emp[0])

    with open(outputfilename, "w", encoding="utf8") as f_out:
        for dept in sorted(d):
            f_out.write("[" + dept + "]\n")
            for name, salary in sorted(d[dept], key=sort_key):
                f_out.write(name + " " + str(salary) + "\n")

    return len(d)
