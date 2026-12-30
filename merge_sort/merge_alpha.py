def merge_sort(names):
    if len(names)<=1:
        return names
    else:
        mid=len(names)//2

        left=names[:mid]
        right=names[mid:]

        print("divide: ",names,"-->",left,right)  #printing division
        left=merge_sort(left)
        right=merge_sort(right)

        return merge(left,right)

def merge(left,right):
    i=0
    j=0
    result=[]

    while i < len(left) and j < len(right):
        if left[i].lower() <= right[j].lower():
            result.append(left[i])
            i=i+1
        else:
            result.append(right[j])
            j=j+1

    result.extend(left[i:])
    result.extend(right[j:])

    print("merge: ",result)

    return result

n=int(input("enter number of students : ")) 
names=[]
for i in range(n):
    value=input("enter name : ")
    names.append(value)
sorted_names=merge_sort(names)
print("names in alphabetic order:")
for name in sorted_names:
    print(name)    