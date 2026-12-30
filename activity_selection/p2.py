def ac(st,fi):
    activities=list(zip(st,fi))
    activities.sort(key=lambda x : x[1])

    selected=[]
    last=0
    for st,fi in activities:
        if st >=last:
            selected.append((st,fi))
            last=fi
    return selected

st=[1,3,0,5,8,5]
fi=[2,4,6,7,9,9]
result=ac(st,fi)
print(result)          