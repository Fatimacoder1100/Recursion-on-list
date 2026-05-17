def arrayTotalSum(a):
    if len(a) == 1:
        return a[0]
    else:
        return a[0] + arrayTotalSum(a[1:])
a = [1,2,3,4,5]

print(arrayTotalSum(a))