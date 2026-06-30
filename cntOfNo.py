def cntOfNo(no1):
    no11 = no1
    list = []
    while(no1 > 0):
        no11 = no1 % 10
        no1 = no1 // 10
        #print(no1)
        list.append(no11)
    print(list)
    return len(list)    
    

def main():
    print("Enter No :")
    no1 = int(input())
    var = cntOfNo(no1)
    print("cnt is",var)
   


if __name__ == "__main__":
    main()    