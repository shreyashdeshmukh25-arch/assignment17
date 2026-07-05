#program to return adddition of factor

import threading

def sum_fact(num):
    sum=0
    for i in range(1,num):
        if num%i==0:
            sum=sum+i
    print(f"summation of factors of {num} is {sum}")    

def main():

    no=int(input("enter the number :"))

    t1=threading.Thread(target=sum_fact,args=(no,))
    t1.start()
    t1.join()


if __name__=="__main__":
    main()            