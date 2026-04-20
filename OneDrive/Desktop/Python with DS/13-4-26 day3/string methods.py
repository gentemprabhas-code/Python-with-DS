name = "Python"



text = "Python"

print(text[0])   # P
print(text[3])   # h

#Slicing
text = "Python Programming"

print(text[0:6])    # Python
print(text[7:18])   # Programming
print(text[:6])     # Python
print(text[7:])     # Programming
print(text[-1])     # g (last character)

#f-strings
name = "Prabhas"
age = 22

print(f"My name is {name} and I am {age} years old")
print("My name is {} and I am {} years old".format(name, age))

#1. lower()
text = "HELLO"
print(text.lower())   # hello

#2. upper()
text = "hello"
print(text.upper())   # HELLO

#strip
text = "  hello  "
print(text.strip())   # hello

#replace
text = "I like Java"
print(text.replace("Java", "Python"))

#find
text = "hello world"
print(text.find("world"))   # 6

#split
text = "apple banana mango"
print(text.split())   # ['apple', 'banana', 'mango']

#join
words = ['apple', 'banana', 'mango']
print(" ".join(words))   # apple banana mango

#startswith
text = "Python"
print(text.startswith("Py"))   # True

#endswith
text = "Python"
print(text.endswith("on"))   # True

#count
text = "banana"
print(text.count("a"))   # 3