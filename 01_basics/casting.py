#Convert: 
#string "123" → int 
#int 50 → string 
a = "123"
b = 50
print(int(a))
print(str(b))

#Add two numbers taken as string input 
c = "50"
d = "100"
e = int(c) + int(d)
print(e, type(e))

#Convert float to int and explain loss 
f = 11.11
g = int(f)
print(g)