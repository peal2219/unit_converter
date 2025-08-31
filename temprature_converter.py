
#for celsius to faherenhit
def c_to_f(c):
    return ((9/5*c)+32)

#for fahrenheit to celsius
def f_to_c(f):
    return ((f-32)*5/9)

def temprature():
    unit=["celsius to faherenhit","fahrenheit to celsius","logout"]
    
    #input function
    def inp():
        try:
            x=float(input("Please Enter The value You Want to convert: "))
            return x
        except:
            print("please enter valid value")
            return inp()
    
    
    while True:
        print("")
        for i in range(1,4):
            print(i,"-->",unit[i-1])
            
        u1=input("please select unit from list")
        if u1 in "12":
            value=inp()
            print("")
            #if user want to convert celsius to fahrenhit
            if u1=="1":
                print(f"{value} celsius is wqual to {c_to_f(value)} fahrenhit")
    
            #if user want to convert fahrenhit to celsius
            elif u1=="2":
                print(f"{value} fahrenhit is equal to {f_to_c(value)} celsius")
        #if user want to close
        elif u1=="3":
            print("thank you for visiting")
            break
            
        else:
            print("please enter proper choice")
    
            
