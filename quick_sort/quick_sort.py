def quick_sort(arr):
    if len(arr)<=1:
        return arr
    else:
        pivot=arr[0]
        left=[]
        right=[]

        for element in arr[1:]:
            if element < pivot:
                left.append(pivot)
            else:
                right.append(pivot)

        return quick_sort(left)+[pivot]+quick_sort(right)

n=int(input("enter size of array : "))
arr=[]
for i in range(n):
  value=int(input("enter value : "))
  arr.append(value)         