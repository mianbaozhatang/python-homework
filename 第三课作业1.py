for i in range(9,0,-1): #从9到1
    for j in range(1,i+1): #从1到i
        print(f"{i}*{j}={i*j}",end="\t")
    print()