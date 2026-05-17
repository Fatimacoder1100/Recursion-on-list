def checkSorted(a):
    if len(a) <= 1:
        return True
    if a[0] <= a[1]:
        return checkSorted(a[1:])
    else:
        return False
    
a = [1,2,3,5,6,8,9]

if checkSorted(a):
    print("The array is sorted..")
else:
    print("The array is not sorted at all..")