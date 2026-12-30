def knapsack(cap,wt,val,n):
    if n==0 and cap==0:
        return 0

    if wt[n-1] <= cap:
        pick=val[n-1] + knapsack(cap-wt[n-1],wt,val,n-1)

        notpick=knapsack(cap,wt,val,n-1)
        return max(pick,notpick)

    else :
        return knapsack(cap,wt,val,n-1)

    