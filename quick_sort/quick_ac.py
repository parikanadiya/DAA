def quick_sort(arr):
   if len(arr)<=1:
      return arr
   pivot=arr[0]
   left=[]
   right=[]

   for element in arr[1:]:
      if element < pivot:
         left.append(element)
      else:
         right.append(element)
   return quick_sort(left)+[pivot]+quick_sort(right)


n=int(input("enter number of elements : "))
arr=[]
for i in range(n):
    value=int(input("enter element: "))   
    arr.append(value)       
sorted_arr=quick_sort(arr)
print(sorted_arr)         
