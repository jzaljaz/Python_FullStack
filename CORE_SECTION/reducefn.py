import functools
li=[1,2,3,4,5]
sum=functools.reduce(lambda x,y:x+y,li)
print(sum)
mult=functools.reduce(lambda x,y:x*y,li)
print("Multiplication:",mult)