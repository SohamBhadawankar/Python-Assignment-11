def CountDigits(No):
    Count=0
    
    while No > 0:
        Count = Count + 1
        No = No // 10
        
    print("Count of digits:",Count)
    
def main():
    No = int(input("Enter a number: "))
    CountDigits(No)
    
if __name__ == "__main__":
    main()