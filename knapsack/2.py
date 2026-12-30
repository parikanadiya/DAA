def knaprec(cap,weight,value,n):
    if n==0 or cap==0:
        return 0
    pick=0
    if weight[n-1] <= cap:
        pick=value[n-1] + knaprec(cap - weight[n-1],weight,value,n-1)
    notpick=knaprec(cap,weight,value,n-1)

    return max(pick,notpick)

def knap(c,weight,value):
    n=len(value)
    return knaprec(c,weight,value,n)
weight=[2,3,4,5]
profit=[3,4,5,6]
cap=9
print("maximum profit",knap(cap,weight,profit))
 
   