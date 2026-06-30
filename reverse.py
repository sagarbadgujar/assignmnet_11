def reverse(no1):
    rev = 0

    while no1 > 0:
        digit = no1 % 10
        rev = rev * 10 + digit
        no1 = no1 // 10

    print("Reverse Number :", rev)
   
     
    

def main():
    print("Enter No :")
    no1 = int(input())
    reverse(no1)
   


if __name__ == "__main__":
    main()    