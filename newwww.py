# a=[10, [20,30], 40]     #what does changing b[1] affect a ?
# b=a.copy()              #why does changing b[0] not affect a ?
# b[1].append(50)
# b[0]=100

# print(a)
# print(b)

# 2nd question
# t=(10,20,[30,40])      expalin why the tuple appear to change even though tuple are immutable 
# t[2].append(50)
# print(t)

#3rd question
# L=[1, 2, 3, 4, 5, 6, 7, 8, 9]        #write the output of each stat..
# print(L[2:8:2])
# print(L[-2:-8:-2])
# print(L[::-3])
# print(L[7:1:-2])

#4th question
# data =(10,20,30,40,50)  #what type of object is b 
# a, *b, c=data
# print(a)
# print(b)
# print(c)

#5th question  explain the output 

# x=[1,2,3]
# y=x
# z=x.copy()

# x.append(4)
# y.append(5)
# z.append(6)

# print(x)
# print(y)
# print(z)

#QUESTION 6  find the error and corect 

# t=(10, 20, 30)
# t[1]=50
# print(t)

#question 7 identify the problem 
# L=[10,20,30,40]

# for x in L:
#     if x==20:         #will this always safely reomeve all matching values ?
#         L.remove(x)   #explain the answer
# print(x)

#8th question what is wrong with following code 

# numbers =(10,20,30)
# numbers.append(40)

# print(numbers)

#nested list 9th question 

L=[
[10,20],
[30,40],
[50,60],
]

print(L[1][0])
print(L[-1][-1])
print(L[0:2])

#rite the output      theen answer:
#what does L[1][0] reprents ?
#what does L[-1][-1] represents ?

#10th question list of tuples 

students =[
    ("amit", 78),
    ("Riya", 92),
    ("Mohit", 85),
    ("Neha", 88),
]

for name, marks in students:
    if marks>= 85:
        print(name)