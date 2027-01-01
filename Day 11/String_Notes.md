<!--  -->
# Python Strings – Complete Theory Notes

## 1. What is a String?

A string is a sequence of characters enclosed inside quotes.

Python mein text ko store karne ke liye String data type use hota hai.

**Examples:**

```python
name = "Lekhani"
college = 'IGDTUW'
message = "Welcome to Python"
```

String mein letters, numbers, spaces aur special characters ho sakte hain.

```python
a = "Python123"
b = "Hello World!"
c = "@#$%"
```

**Important:** Even if a string contains only numbers, it is still a string if enclosed in quotes.

```python
a = "123"
b = 123

print(type(a))  # str
print(type(b))  # int
```

## 2. Ways to Create a String

Python mein strings create karne ke 3 common ways hain.

### A. Single Quotes

```python
name = 'Python'
```

### B. Double Quotes

```python
name = "Python"
```

### C. Triple Quotes

Triple quotes are used for multiline strings.

```python
message = """Hello,
Welcome to Python.
Let's learn Strings."""
```

Both triple single quotes (`'''`) and triple double quotes (`"""`) work.

## 3. String Indexing

Indexing means accessing individual characters of a string using their position.

Python uses zero-based indexing, which means the first character starts at index 0.

Example:

```python
word = "PYTHON"

print(word[0])  # P
print(word[1])  # Y
print(word[2])  # T
print(word[3])  # H
```

Index positions:

| Character | P | Y | T | H | O | N |
|---|---|---|---|---|---|---|
| Positive Index | 0 | 1 | 2 | 3 | 4 | 5 |

### Negative Indexing

Negative indexing accesses characters from the end of the string.

- `-1` = Last character
- `-2` = Second last character
- `-3` = Third last character

```python
word = "PYTHON"

print(word[-1])  # N
print(word[-2])  # O
print(word[-3])  # H
```

Index positions:

| Character | P | Y | T | H | O | N |
|---|---|---|---|---|---|---|
| Negative Index | -6 | -5 | -4 | -3 | -2 | -1 |

**Remember:** Accessing an index outside the string's range raises an `IndexError`.

## 4. String Slicing

Slicing means extracting a portion of a string.

**Syntax:**

```python
string[start:end:step]
```

- `start`: Starting index (included).
- `end`: Ending index (excluded).
- `step`: Number of positions to move each time.

### Example 1: Basic Slicing

```python
word = "PYTHON"

print(word[0:3])
```

Output:

```text
PYT
```

Why? It takes characters at index 0, 1 and 2. Index 3 is excluded.

### Example 2: Slicing Without Start

```python
word = "PYTHON"

print(word[:4])
```

Output:

```text
PYTH
```

It starts from index 0 by default.

### Example 3: Slicing Without End

```python
word = "PYTHON"

print(word[2:])
```

Output:

```text
THON
```

It continues until the end of the string.

### Example 4: Negative Slicing

```python
word = "PYTHON"

print(word[-4:-1])
```

Output:

```text
THO
```

### Example 5: Using Step

```python
word = "PYTHON"

print(word[::2])
```

Output:

```text
PTO
```

It takes every second character.

### Example 6: Reverse a String

```python
word = "PYTHON"

print(word[::-1])
```

Output:

```text
NOHTYP
```

A step of `-1` moves backwards through the string.

## 5. String Immutability

Strings in Python are immutable.

Immutable means that once a string is created, its individual characters cannot be changed directly.

Example:

```python
word = "PYTHON"

word[0] = "J"
```

This produces a `TypeError`.

### Correct Way to Modify a String

Create a new string instead.

```python
word = "PYTHON"

word = "J" + word[1:]

print(word)
```

Output:

```text
JYTHON
```

**Important:** String methods generally return a new string rather than modifying the original string.

## 6. Important String Methods

String methods are built-in operations that help us work with and manipulate strings.

### A. upper()

Converts all characters into uppercase.

```python
name = "lekhani"

print(name.upper())
```

Output: `LEKHANI`

### B. lower()

Converts all characters into lowercase.

```python
name = "PYTHON"

print(name.lower())
```

Output: `python`

### C. capitalize()

Converts the first character to uppercase and the remaining characters to lowercase.

```python
text = "hello PYTHON"

print(text.capitalize())
```

Output: `Hello python`

### D. title()

Converts the first character of each word to uppercase.

```python
text = "welcome to python programming"

print(text.title())
```

Output: `Welcome To Python Programming`

### E. swapcase()

Converts uppercase characters to lowercase and lowercase characters to uppercase.

```python
text = "PyThOn"

print(text.swapcase())
```

Output: `pYtHoN`

### F. strip()

Removes whitespace from the beginning and end of a string.

```python
text = "   Python   "

print(text.strip())
```

Output: `Python`

### G. lstrip()

Removes whitespace from the left side.

```python
text = "   Python   "

print(text.lstrip())
```

Output: `Python   `

### H. rstrip()

Removes whitespace from the right side.

```python
text = "   Python   "

print(text.rstrip())
```

Output: `   Python`

### I. replace()

Replaces a particular substring with another substring.

**Syntax:**

```python
string.replace(old, new, count)
```

The `count` argument is optional.

```python
text = "I like Java"

print(text.replace("Java", "Python"))
```

Output: `I like Python`

Using count:

```python
text = "apple apple apple"

print(text.replace("apple", "mango", 2))
```

Output: `mango mango apple`

### J. find()

Returns the index of the first occurrence of a substring.

If the substring is not found, it returns `-1`.

```python
text = "Python Programming"

print(text.find("P"))
print(text.find("gram"))
print(text.find("Java"))
```

Output:

```text
0
10
-1
```

### K. index()

Works similarly to `find()`, but raises a `ValueError` if the substring is not found.

```python
text = "Python"

print(text.index("t"))
```

Output: `2`

### L. count()

Counts how many times a substring occurs.

```python
text = "banana"

print(text.count("a"))
```

Output: `3`

### M. startswith()

Checks whether a string starts with a particular value.

Returns `True` or `False`.

```python
text = "Python Programming"

print(text.startswith("Python"))
```

Output: `True`

### N. endswith()

Checks whether a string ends with a particular value.

```python
text = "Python Programming"

print(text.endswith("Programming"))
```

Output: `True`

### O. split()

Splits a string into a list of smaller strings.

```python
text = "Python is easy"

result = text.split()

print(result)
```

Output:

```python
['Python', 'is', 'easy']
```

Using a separator:

```python
text = "apple,mango,banana"

print(text.split(","))
```

Output:

```python
['apple', 'mango', 'banana']
```

### P. join()

Joins elements of an iterable into a single string using a separator.

```python
words = ["Python", "is", "easy"]

result = " ".join(words)

print(result)
```

Output:

```text
Python is easy
```

### Q. isalpha()

Checks whether all characters are alphabetic.

```python
print("Python".isalpha())   # True
print("Python123".isalpha()) # False
```

Spaces and numbers make the result `False`.

### R. isdigit()

Checks whether all characters are digits.

```python
print("12345".isdigit())  # True
print("123abc".isdigit()) # False
```

### S. isalnum()

Checks whether all characters are letters or digits.

```python
print("Python123".isalnum()) # True
print("Python 123".isalnum()) # False
```

A space is not alphanumeric.

### T. isspace()

Checks whether all characters in a non-empty string are whitespace.

```python
print("   ".isspace())  # True
print("Hello".isspace()) # False
```

## 7. String Concatenation

Concatenation means joining two or more strings using the `+` operator.

```python
first = "Hello"
second = "Python"

result = first + " " + second

print(result)
```

Output:

```text
Hello Python
```

## 8. String Repetition

The `*` operator repeats a string a specified number of times.

```python
word = "Python "

print(word * 3)
```

Output:

```text
Python Python Python
```

## 9. Membership Operators

The `in` and `not in` operators check whether a substring exists inside a string.

### in

```python
text = "Python Programming"

print("Python" in text)
```

Output: `True`

### not in

```python
text = "Python Programming"

print("Java" not in text)
```

Output: `True`

## 10. Length of a String

The `len()` function returns the total number of characters in a string, including spaces and special characters.

```python
text = "Hello Python"

print(len(text))
```

Output: `12`

Remember: `len()` is a built-in function, not a string method.

## 11. Escape Characters

Escape characters are special sequences that help us include special formatting or characters inside strings.

| Escape Character | Meaning |
|---|---|
| `\n` | New line |
| `\t` | Tab space |
| `\\` | Backslash |
| `\'` | Single quote |
| `\"` | Double quote |

Example:

```python
print("Hello\nPython")
```

Output:

```text
Hello
Python
```

Example with tab:

```python
print("Hello\tPython")
```

Output:

```text
Hello    Python
```

## 12. String Formatting

String formatting allows us to insert variables and expressions into strings.

### A. f-strings

The most commonly recommended modern approach.

```python
name = "Lekhani"
age = 20

print(f"My name is {name} and I am {age} years old.")
```

Output:

```text
My name is Lekhani and I am 20 years old.
```

You can also use expressions:

```python
a = 10
b = 20

print(f"Sum = {a + b}")
```

Output: `Sum = 30`

### B. format() Method

```python
name = "Lekhani"
age = 20

print("My name is {} and I am {} years old.".format(name, age))
```

### C. % Formatting

An older formatting approach.

```python
name = "Lekhani"
age = 20

print("My name is %s and I am %d years old." % (name, age))
```

Common format specifiers:

- `%s` – String
- `%d` – Integer
- `%f` – Floating-point number

## 13. Raw Strings

A raw string treats backslashes as literal characters instead of interpreting them as escape sequences.

Use the `r` prefix.

```python
path = r"C:\Users\Lekhani\Desktop"

print(path)
```

This is particularly useful when working with Windows file paths and regular expressions.

## 14. Important Differences

| Method / Function | Purpose |
|---|---|
| `find()` | Returns index or -1 |
| `index()` | Returns index or raises ValueError |
| `count()` | Counts occurrences |
| `replace()` | Replaces text |
| `split()` | String to list |
| `join()` | Iterable of strings to string |
| `strip()` | Removes surrounding whitespace |
| `len()` | Returns string length |
| `upper()` | Converts to uppercase |
| `lower()` | Converts to lowercase |

## 15. Common Mistakes to Avoid

1. Forgetting that string indexing starts at 0.
2. Assuming the ending index in slicing is included.
3. Trying to modify a string character directly.
4. Confusing `find()` and `index()`.
5. Forgetting that `split()` returns a list.
6. Using `join()` with non-string elements without converting them.
7. Assuming `strip()` removes spaces from the middle of a string.
8. Forgetting that `len()` counts spaces too.
9. Assuming string methods modify the original string.
10. Confusing `isdigit()` with `isalpha()`.

---

## Quick Revision

- String = Sequence of characters.
- Indexing = Accessing individual characters.
- Slicing = Extracting a portion of a string.
- Negative indexing = Accessing characters from the end.
- Strings are immutable.
- Concatenation = Joining strings.
- Repetition = Repeating strings.
- Membership = Checking whether text exists.
- String methods = Operations for working with strings.
- Formatting = Inserting variables into strings.

**End of Python Strings Theory Notes.**