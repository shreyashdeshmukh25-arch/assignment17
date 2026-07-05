#program to return sum of digits of in given num

import threading

def dis_l_no(num):
            num=str(num)
            sum=0
            for i in num:
                   i=int(i)
                   sum=sum+i
            print(sum)       

def main():

    no=int(input("enter the number :"))

    t1=threading.Thread(target=dis_l_no,args=(no,))
    t1.start()

if __name__=="__main__":
    main()           