# calculator

def cal(no1,no2):
    add=no1+no2
    sub=no1-no2
    mult=no1*no2
    div=no1/no2
    return add , sub ,mult , div


def main():
    no1=int(input("enter the number1:"))
    no2=int(input("enter the number2:"))

    ret1,ret2,ret3,ret4=cal(no1,no2)

    print("addition is :",ret1)
    print("substractionn is :",ret2)
    print("multiplication is :",ret3)
    print("division  is :",ret4)


    if __name__=="__main__":
          main()