'''s={}
print(type(s))
s=set()
print(type(s))'''
'''s= { 1,2,4,4,4,9,"ayush"}
print(s)
print(type(s))
print(len(s))
print(s.remove(1))
print(s)
print(s.pop())
print(s)'''
s1 = { 1,2,3,4,7}
s2={1,5,6,7}
s3={1,2}
print(s1.union(s2))
print(s1.intersection(s2))
print({1,2}.issubset(s1))
print({5,6}.issubset(s1))
print(s1.issuperset(s2))
print(s1.issuperset(s3))
#print(s1.clear())
print(s1)
s4 = s1.copy()
print(s4)