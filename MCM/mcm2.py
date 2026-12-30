mc=[[-1 for i in range(50)] for j in range(50)]

def dp(p,i,j):
    if i==j:
        return 0
    if mc[i][j]!=-1:
        return mc[i][j]
    
    mc[i][j]=99999

    for k in range(i,j):
        a=dp(p,i,k)
        b=dp(p,k+1,j)

        cost=p[i-1]*p[k]*p[j]

        mc[i][j]=min(mc[i][j],a + b + cost)
    return mc[i][j]   

def matrix(p,n):
    i=1
    j=n-1

    result=dp(p,i,j)
    print("\n DP table")

    for row in mc[1:n]:
        print(row[1:n])
    return result

arr=[5,10,15,20,25]
n=len(arr)
print("minimum number of multiplication is : ")
print(matrix(arr,n))    
