import time
s1={'a','b','c','d','e','a','b'}
s2=frozenset(s1)
print(s2)
print(type(s2))
for x1 in s2:  
    print(x1)
time.sleep(2)