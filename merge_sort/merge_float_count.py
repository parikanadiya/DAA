#sort 15 floating point numbers and also count and display how many comparison are made
count=0
def merge_sort(arr):
    if len(arr)<=1:
        return arr
    else:
        mid=len(arr)//2

        left=arr[:mid]
        right=arr[mid:]

        left=merge_sort(left)
        right=merge_sort(right)

        return merge(left,right)

def merge(left,right):
    global count
    i=0
    j=0
    result=[]

    while i < len(left) and j < len(right):
        count += 1
        if left[i] <= right[j]:
            result.append(left[i])
            i=i+1
        else:
            result.append(right[j])
            j=j+1

    result.extend(left[i:])
    result.extend(right[j:])

    return result

arr=[]
print("please enter 15 floating points ")
for i in range(15):
    while True:
        value=input("enter element: ")
        if "." in value:
            arr.append(float(value))
            break
        print("please enter a valid floating point number")

sorted_arr=merge_sort(arr)
print(sorted_arr)
print("comparison count: ",count)
                 