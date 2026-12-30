def mcm(p,n):

    dp=[[0]*n for i in range(n)]
    
    for length in range(2, n):
        for i in range(1,n-length+1):
            j=i+length-1
            dp[i][j]=float('inf')

            for k in range(i,j):
                cost=(dp[i][k]+ dp[k+1][j] + p[i-1]*p[k]*p[j])
                dp[i][j]=min(dp[i][j],cost)
    return dp[1][n-1]

p=[1,5,4,3,2,1]
n=len(p)
result=mcm(p,n)
print("result : ",result)                