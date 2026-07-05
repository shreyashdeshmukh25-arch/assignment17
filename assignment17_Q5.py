#program to check prime or not prime

import threading

def chkprime(num):
    chklist=[]
    for i in range(1,num+1):
        ans=num%i
        chklist.append(ans)
    freq=0
    for ele in chklist:
        if ele==0:
            freq=freq+1
    if freq==2:
        print(f"{num} number  is prime")
    else:
        print(f"{num} number is not prime")                
        
            
     

def main():

    no=int(input("enter the number :"))

    t1=threading.Thread(target=chkprime,args=(no,))
    t1.start()
    t1.join()


if __name__=="__main__":
    main()            