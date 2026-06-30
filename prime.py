def isPrime(no1):
    
    i = 2
    while i * i <= no1:
        if no1 % i == 0:
            return False
        i = i +  1
    return True  

def main():
    print("Enter No :")
    no1 = int(input())
    var = isPrime(no1)
    if(var):
        print("No is Prime")
    else:
        print("No is Not Prime")
            


if __name__ == "__main__":
    main()        