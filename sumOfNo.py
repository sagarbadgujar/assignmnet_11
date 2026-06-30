def sumOfNo(no1):
    no11 = no1
    sum = 0
    while(no1 > 0):
        no11 = no1 % 10
        no1 = no1 // 10
        sum = sum + no11
        
    return sum    
     
    

def main():
    print("Enter No :")
    no1 = int(input())
    var = sumOfNo(no1)
    print("Sum is",var)
   


if __name__ == "__main__":
    main()    