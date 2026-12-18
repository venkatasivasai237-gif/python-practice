Python 3.13.14 (tags/v3.13.14:fd17997, Jun 10 2026, 13:03:48) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> variables
Traceback (most recent call last):
  File "<pyshell#0>", line 1, in <module>
    variables
NameError: name 'variables' is not defined
>>> #variables
>>> a=10
>>> print(10)
10
>>> print(b)
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    print(b)
NameError: name 'b' is not defined
>>> c=20
>>> print(c)
20
>>> x=100
>>> print(x)
100
>>> 
>>> z=50
>>> print(z)
50
>>> a=3
>>> b=4
>>> print(a+b)
7
>>> print(a,b)
3 4
>>> 8=30
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
>>> a8=30
>>> print(a8)
30
>>> 9b=10
SyntaxError: invalid decimal literal
>>> name="pooja"
>>> print(name)
pooja
>>> print("name")
name
>>> city="vja"
>>> print("city")
city
year="2026"
print("year")
year
a=10
 a=10
 
SyntaxError: unexpected indent
_a=30
print(a)
10
_a=20
print(_a)
20
_=40
print(_)
40
@=8
SyntaxError: invalid syntax
$=9
SyntaxError: invalid syntax
a,b,2,3,4
(10, 4, 2, 3, 4)
a,b,c=2,3,4
print(a,b,c)
2 3 4
a=4,b=9
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
a=4;b=7
print(a+b)
11
a,b,c=2,3,4,5,6,7,8,9
Traceback (most recent call last):
  File "<pyshell#43>", line 1, in <module>
    a,b,c=2,3,4,5,6,7,8,9
ValueError: too many values to unpack (expected 3)
a,b,c=10
Traceback (most recent call last):
  File "<pyshell#44>", line 1, in <module>
    a,b,c=10
TypeError: cannot unpack non-iterable int object
a=b=c=10
printa(a,b,c)
Traceback (most recent call last):
  File "<pyshell#46>", line 1, in <module>
    printa(a,b,c)
NameError: name 'printa' is not defined. Did you mean: 'print'?
a=b=c=10
print(a,b,c)
10 10 10
a,b,c=(10,20,30)
print(a,b,c)
10 20 30
first name="pooja"
SyntaxError: invalid syntax
first_name="pooja'
SyntaxError: unterminated string literal (detected at line 1)
first_name='pooja"
SyntaxError: unterminated string literal (detected at line 1)
first_name="pooja"
print(first_name)
pooja
firstname="pooja"
print(firstname)
pooja
fname=pooja
Traceback (most recent call last):
  File "<pyshell#58>", line 1, in <module>
    fname=pooja
NameError: name 'pooja' is not defined
fname="pooja"
1name="ch"
SyntaxError: invalid decimal literal
fname="pooja"
lname="ch"
print(fname+lname)
poojach
print(fname+""+lname)
poojach
print(fname+" "+lname)
pooja ch
print(fname,lname)
pooja ch
a=2,3,4,5,6,7,8,9,10
print(a)
(2, 3, 4, 5, 6, 7, 8, 9, 10)
ifa=5
if=5
SyntaxError: invalid syntax
elif=9
SyntaxError: invalid syntax
b=10
print(b)
10
del a
del  a
Traceback (most recent call last):
  File "<pyshell#75>", line 1, in <module>
    del  a
NameError: name 'a' is not defined. Did you mean: 'a8'?
del  b
print(b)
Traceback (most recent call last):
  File "<pyshell#77>", line 1, in <module>
    print(b)
NameError: name 'b' is not defined
name="pooja"
print(a)
Traceback (most recent call last):
  File "<pyshell#79>", line 1, in <module>
    print(a)
NameError: name 'a' is not defined. Did you mean: 'a8'?
name="pooja"
print(name)
pooja
NAME="pooja"
print(NAME)
pooja
#rules for naming variables
it should start with a letter or underscore
SyntaxError: invalid syntax
