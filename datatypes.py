Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #datatype conversions
>>> #int
>>> int(8)
8
>>> int(6.7)
6
>>> int("pooja")
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int("pooja")
ValueError: invalid literal for int() with base 10: 'pooja'
>>> int(6+9j)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    int(6+9j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
int(True)
1
int(False)
0
