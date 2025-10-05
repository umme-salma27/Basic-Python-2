def sum(sum1,sum2,sum3=0,sum4=0):
    result=sum1+sum2+sum3+sum4
    print("Result = ",result)

sum(4,6)

#args
def all_num(*numbers):
    sum=0
    for num in numbers:
      sum=sum+num
    return sum

total=all_num(2,3,5,5)
print("SUM = ", total)