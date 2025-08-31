
import length as l

#input function
def inp():
    try:
        x=float(input("Please Enter The value You Want to convert: "))
        return x
    except:
        print("please enter valid value")
        return inp()

def length():
    while True:
        print("")
        units=['meter','kilo-meter','centi-meter','mile','foot','inch','log-out']
        c=1
        for i in units:
            print(c,"-->",i)
            c+=1
        print("")
        u1=input("Please Select Unit From List")#first unit
        if u1=="7":
            print("thank you for visit")
            break
        elif u1 in "123456":
            u2=input("Please Select Unit You Want To Convert")#second unit
            
            if u2 in "123456":
                value=abs(inp())
                print("")
                #if user want to convert meter into other
                if u1=="1":
                    
                    if u2=="1":
                        print(f"{value} meter is equal to {value} meters")
                    elif u2=="2":
                        print(f"{value} meter is equal to {l.m_to_km(value)} kilometers")
                    elif u2=="3":
                        print(f"{value} meter is equal to {l.m_to_cm(value)} centimeters")
                    elif u2=="4":
                        print(f"{value} meter is equal to {l.m_to_mi(value)} miles")
                    elif u2=="5":
                        print(f"{value} meter is equal to {l.m_to_ft(value)} foots")
                    elif u2=="6":
                        print(f"{value} meter is equal to {l.m_to_inch(value)} inches" )
                
                
                #if User Want Kilometer To Other Unit
                elif u1=="2":
                    m=l.km_to_m(value)
                    if u2=="1":
                        print(f"{value} kilo-meter is equal to {m} meters")
                    elif u2=="2":
                        print(f"{value} kilometer is equal to {value} kilometer")
                    elif u2=="3":
                        print(f"{value} kilo-meter is equal to {l.m_to_cm(m)} centimeter")
                    elif u2=="4":
                        print(f"{value} kilo-meter is equal to {l.m_to_mi(m)} miles")
                    elif u2=="5":
                        print(f"{value} kilo-meter is equal to {l.m_to_ft(m)} foots")
                    elif u2=="6":
                        print(f"{value} kilo-meter is equal to {l.m_to_inch(m)} inches")
    
                #if user want to convert centi-metr into other unit
                elif u1=="3":
                    m=l.cm_to_m(value)
                    if u2=="1":
                        print(f"{value} centimeter is equal to {m} meters")
                    elif u2=="2":
                        print(f"{value} centimeter is equal to {l.m_to_km(m)} kilometers")
                    elif u2=="3":
                        print(f"{value} centimeter is equal to {l.m_to_cm} centimeters")
                    elif u2=="4":
                        print(f"{value} centimeter is equal to {l.m_to_mi(m)} miles")
                    elif u2=="5":
                        print(f"{value} centimeter is equal to {l.m_to_ft(m)} foots")
                    elif u2=="6":
                        print(f"{value} centimeter is equal to {l.m_to_inch(m)} inches" )
    
                #if user want to convert mile into other unit
                elif u1=="4":
                    m=l.mi_to_m(value)
                    if u2=="1":
                        print(f"{value} mile is equal to {m} meters")
                    elif u2=="2":
                        print(f"{value} mile is equal to {l.m_to_km(m)} kilometers")
                    elif u2=="3":
                        print(f"{value} mile is equal to {l.m_to_cm(m)}centimeters")
                    elif u2=="4":
                        print(f"{value} mile is equal to {l.m_to_mi(m)} miles")
                    elif u2=="5":
                        print(f"{value} mile is equal to {l.m_to_ft(m)} foots")
                    elif u2=="6":
                        print(f"{value} mile is equal to {l.m_to_inch(m)} inches" )
    
                #if user want to convert foots into other unit
                elif u1=="5":
                    m=l.ft_to_m(value)
                    if u2=="1":
                        print(f"{value} foot is equal to {m} meters")
                    elif u2=="2":
                        print(f"{value} foot is equal to {l.m_to_km(m)} kilometers")
                    elif u2=="3":
                        print(f"{value} foot is equal to {l.m_to_cm(m)} centimeters")
                    elif u2=="4":
                        print(f"{value} foot is equal to {l.m_to_mi(m)} miles")
                    elif u2=="5":
                        print(f"{value} foot is equal to {l.m_to_ft(m)} foots")
                    elif u2=="6":
                        print(f"{value} foot is equal to {l.m_to_inch(m)} inches" )
    
                #if user want to inches into other
                elif u1=="6":
                    m=l.ft_to_m(value)
                    if u2=="1":
                        print(f"{value}  inches is equal to {m} meters")
                    elif u2=="2":
                        print(f"{value} inches is equal to {l.m_to_km(m)} kilometers")
                    elif u2=="3":
                        print(f"{value} inches is equal to {l.m_to_cm(m)} centimeters")
                    elif u2=="4":
                        print(f"{value} inches is equal to {l.m_to_mi(m)} miles")
                    elif u2=="5":
                        print(f"{value} inches is equal to {l.m_to_ft(m)} foots")
                    elif u2=="6":
                        print(f"{value} inches is equal to {l.m_to_inch(m)} inches" )
                
    
                            
                    
            else:
                print("Please Select Proper Unit")
        else:
            print("Please Select Proper Unit")
    
    
    
