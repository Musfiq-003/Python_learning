x = 'Welcome'
print(x[3])

x = 'Hello World'
print(len(x))

txt = 'The best things in life are free!'
if 'free' in txt:
  print('Yes, free is present in the text.')



#Slicing Strings

x= 'hello world'
print(x[0:7])

x = 'Welcome'
print(x[3:5])

txt = "Hello World"
x = txt[0]
print(x)

txt = "Hello World"
x = txt[2:5]
print(x)

x = 'Welcome'
print(x[3:])


#Modify Strings

print('Welcome'.upper())

print('Welcome'.lower())

txt = " Hello World "
x = txt.strip()
print(x)

txt = "   Hello   "

print(txt.strip())   # "Hello"
print(txt.lstrip())  # "Hello   "
print(txt.rstrip())  # "   Hello"

txt = "Hello World"
txt = txt.replace("H", "J")
print(txt) 


#Concatenate Strings

x = 'Welcome'
y = 'Coders'
print(x + y)

a = 'Join'
b = 'the'
c = 'party'
print(a + ' ' + b + ' ' + c)

x = 9
print(f'The price is {x:.2f} dollars')