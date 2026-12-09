t=(12,20,30,76,1,1222)
maximum=0
minimum=0
for i in t:
    if i>maximum:
        maximum=i
    else:
        minimum=i
print("Maximum of elements in the tuple is:", maximum)
print("Minimum of elements in the tuple is:", minimum)