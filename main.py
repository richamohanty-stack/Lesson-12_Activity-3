num=int(input("Enter a number: "))
t=num
num_length=0

while t>0:
    num_length=num_length+1
    t=int(t/10)

if num_length>=4:
    num_length=int(num_length/2)
    check=0
    while num>0:
        remainder=num%10
        if check==num_length:
            mid1=remainder
        elif check==num_length-1:
            mid2=remainder
        num=int(num/10)
        check=check+1

product=mid1*mid2
print("\nProduct of Mid digits (" + str(mid1)+"*"+str(mid2)+") =",product)