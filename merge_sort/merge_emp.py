#merge sort to sort employeeID , name,salary by salary in asecnding order

def merge_sort(employees):
    if len(employees)<=1:
        return employees
    else:
        mid=len(employees)//2

        left=employees[:mid]
        right=employees[mid:]

        left=merge_sort(left)
        right=merge_sort(right)

        return merge(left,right)

def merge(left,right):
    i=0
    j=0
    result=[]

    while i < len(left) and j < len(right):
        if left[i][2] <= right[i][2]:
            result.append(left[i])
            i=i+1
        else:
            result.append(right[j])
            j=j+1

    result.extend(left[i:])
    result.extend(right[j:])

    return result

n=int(input("enter number of employees : "))
employees=[]
for i in range(n):
    id=int(input(f"enter employee{i+1} id : "))
    name=input("enter name : ")
    salary=float(input("enter salary : "))

    employees.append((id,name,salary))

sorted_sal=merge_sort(employees)
print("employees sorted by salary : ")
for emp in sorted_sal:
    print(emp)
 
    
