def CheckPrime(No):
    if No <= 1:
        print("Not Prime")
    else:
        for i in range(2, No):
            if No % i == 0:
             print("Not prime")
        else:
            print("Prime number")
            
def main():
    No = int(input("Enter a number: "))
    CheckPrime(No)
    
if __name__ == "__main__":
    main()