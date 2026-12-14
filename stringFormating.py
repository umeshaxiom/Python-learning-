# #normal formating
a=4
b=3
sum=a+b

# Normal formatting 
print("sum is {}".format(sum))
print("language is {}".format("python"))

print("sum of {} & {} is {}".format(a, b, sum))

# index based formating
print("sum of {1} & {0} is {2}".format(a, b, sum))

#value based formating 
print("sum of {c} & {d}".format(c=10, d=10))


# f strings 
no=20
no2=20
print(f"sum of {no} & {no2} is {no+no2}")

