def SumDigits(No):
    
    Digit = 0
    iSum  = 0
    while(No != 0):
        iSum = iSum + Digit
        No = No // 10   

        return iSum

def main():
    No = 0

    print("Enter Number :")
    No = int(input())

    Ret = SumDigits(No)

    print("Summation of Digits :", Ret)

    
main()