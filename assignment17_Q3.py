#program to return factorial

import threading

def fact(num):
    mult=1
    for i in range(1,num+1):
        mult=mult*i
    print(f"factorial of {num} is {mult}") 

def main():

    no=int(input("enter the number :"))

    t1=threading.Thread(target=fact,args=(no,))
    t1.start()
    t1.join()


if __name__=="__main__":
    main()            