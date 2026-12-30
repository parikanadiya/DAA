def knapsackRec(cap,profit,weight,n):

    if n==0 or cap==0:
        return 0
    pick=0

    if weight[n-1] <= cap:
        pick=profit[n-1] + knapsackRec(cap-weight[n-1],profit,weight,n-1)
    notpick=knapsackRec(cap,profit,weight,n-1)

    return max(pick,notpick)

def knapsack(cap,profit,weight):
    n=len(profit)
    return knapsackRec(cap,profit,weight,n)

weight=[2,3,4,5]
profit=[3,4,5,6]
cap=9
print("maximum profit",knapsack(cap,profit,weight))
