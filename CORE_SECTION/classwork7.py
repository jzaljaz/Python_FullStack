#map,reduce,filter


names = ['alin', 'arun', 'anu']
result1= list(map(lambda x:x.capitalize(),names))
print(result1)

users = ['user1', 'user2']
result2=list(map(lambda x:x + "@gmail.com",users))
print(result2)

words = ['hello', ' ', 'world', ' ', 'python']
result3=list(filter(lambda x:x==" ",words))
print(result3)

names2 = ['Anu', 'Neenu', 'Arun', 'Ravi']
result4=list(filter(lambda x:x[0]=="A",names2))
print(result4)

words2 = ['Python', 'is', 'fun']
import functools
result5=functools.reduce(lambda a,b:a+b,words2)
print(result5)


nums = [2, 3, 4]
result6=functools.reduce(lambda a,b:a*b,nums)
print(result6)

words3 = ["apple", "banana", "cherry"]
result7=list(map(lambda x:x[0],words3))
print(result7)

nums2 = [5, 10, 15]
result8=list(map(lambda a:a+10,nums2))
print(result8)



l=[12,-4,78,-34,90,45,16,26,-2,-11,3]
    # #Sum of positive even numbers
pos_even=list(filter(lambda a:a%2==0 and a>0,l))
print(pos_even)

    # #Sum of Positive Odd numbers
pos_odd=list(filter(lambda a:a%2!=0 and a>0,l))
print(pos_odd)

    # #Sum of Negative  odd numbers
neg_odd=list(filter(lambda a:a%2!=0 and a<0,l))
print(neg_odd)

    # #Sum of Negatve Even numbers
neg_even=list(filter(lambda a:a%2==0 and a<0,l))
print(neg_even)

    # #Count of Positive numbers
pos_no=list(filter(lambda a:a>0,l))
print(len(pos_no))
    # #Count of negative numbers
neg_no=list(filter(lambda a:a<0,l))
print(len(neg_no))


nums4 = ["1", "2", "3", "4"]
print(list(map(lambda x:int(x),nums4)))




numsss=["a","b","c","d"]
print(numsss[3::-1])