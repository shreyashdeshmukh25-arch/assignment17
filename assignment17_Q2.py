#program to print stars

import threading

def dis_str(num):
    for i in range(0,num):
        print("* "*num)

def main():

    no=int(input("enter the number :"))

    t1=threading.Thread(target=dis_str,args=(no,))
    t1.start()

if __name__=="__main__":
    main()            