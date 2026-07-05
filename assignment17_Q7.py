#program to print 12345

import threading

def dis_str(num):
            for j in range(0,num):
                store=""     
                for i in range(1,num+1):
                    i=str(i)
                    store=store+i+" "
                print(store)

def main():

    no=int(input("enter the number :"))

    t1=threading.Thread(target=dis_str,args=(no,))
    t1.start()

if __name__=="__main__":
    main()           