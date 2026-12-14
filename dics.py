info={
    "name":"umesh",
    "subject":["math","science"],
    3.14:"PI"
}

print(info)
print(info["name"])  #it is mutable we can chane value at there index 

#dics methods

print(info.keys())     # return all keys
dics_key=info.keys()
dics_key=list(info.keys())    
print(type(dics_key))

print(info.values())    # return all values
print(info.items())     # return (key,val) pairs 

print(info.get("cgpa2"))  # return val acc. to key 
print("this is ")

info.update({
    "city": "jaipur"
})
print(info)
 