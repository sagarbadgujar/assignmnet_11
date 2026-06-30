def palindrome(no1):
    rev = 0
    orgno = no1
    while no1 > 0:
        digit = no1 % 10
        rev = rev * 10 + digit
        no1 = no1 // 10

    if(orgno == rev):
        print(" Number is palindrome:", rev)
   
     
    

def main():
    print("Enter No :")
    no1 = int(input())
    palindrome(no1)
   


if __name__ == "__main__":
    main()    