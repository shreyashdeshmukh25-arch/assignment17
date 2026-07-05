#program to return no.s in given num

import threading

def dis_l_no(num):
            num=str(num)
            print(f"the digits is given numer is {len(num)}")

def main():

    no=int(input("enter the number :"))

    t1=threading.Thread(target=dis_l_no,args=(no,))
    t1.start()

if __name__=="__main__":
    main()           