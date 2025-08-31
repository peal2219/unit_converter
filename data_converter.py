import data as d

#function for validation of input value 
def inp():
    try:
        x=float(input("Please Enter The value You Want to convert: "))
        return x
    except:
        print("please enter valid value")
        return inp()

def data():

    unit=["MB","KB","GB","TB","logout"]
    
    while True:
        for i in range(1,6):
            print(i,"-->",unit[i-1])
    
        # first unit user want to convert
        u1=input("select inpiut You want to convert")
        if u1 in "1234":
            #second unit user want to convert
            u2=input("please select second unit you want to convert")
            #cheking unit is valid or not
            if u2 in "1234":
                value=abs(inp())#calling input function
                if u1=="1":
                    #if user want to convert mb to mb
                    if u2=="1":
                        print(f"{value} Mega Byte is equal to {value} megabyte")
                    #if user want to convert mb to kb
                    elif u2=="2":
                        print(f"{value} MegaByte Is equal to {d.mb_to_kb(value)} KiloByte")
                    #if user want to convert mb to gb
                    elif u2=="3":
                        print(f"{value} MegaByte is equal to {d.mb_to_gb(value)} GigaByte")
                    #if user want to convert mb to tb
                    elif u2=="4":
                        print(f"{value} MegaByte is equal to {d.mb_to_tb(value)} TeraByte")
                #if user want to kb to other    
                elif u1=="2":
                    mb=d.kb_to_mb(value)
                    #if user want to convert kb to mb
                    if u2=="1":
                        print(f"{value} KiloByte is equal to {mb} Megabyte")
                    #if user want to convert kb to kb
                    elif u2=="2":
                        print(f"{value} KiloByte is equal to {value} KiloByte")
                    #if user want to convert kb to gb
                    elif u2=="3":
                        print(f"{value} KiloByte is equal to {d.mb_to_gb(mb)} GigaByte")
                    #if user want to convert kb to tb
                    elif u2=="4":
                        print(f"{value} Kilobyte is equal to {d.mb_to_tb(mb)} TegaByte ")
                #if user want to convert gb to other
                elif u1=="3":
                    mb=d.gb_to_mb(value)
                    #if user want to gb to mb
                    if u2=="1":
                        print(f"{value} GigaByte is Equal to {mb} MegaByte")
                    #if user want gb to kb
                    elif u2=="2":
                        print(f"{value} GigaByte is equal to {d.mb_to_kb(mb)} KiloByte")
                    #if user want gb to gb
                    elif u2=="3":
                        print(f"{value} GigaByte is equal to {value} Gigabyte")
                    #if user want gb to tb
                    elif u2=="4":
                        print(f"{value} GigaByte is equal to {d.mb_to_tb(mb)} TegaByte")
                #if user want to convert tb to other
                elif u1=="4":
                    mb=d.tb_to_mb(value)
                    #if user want to tb to mb
                    if u2=="1":
                        print(f"{value} TeraByte is Equal to {mb} MegaByte")
                    #if user want tb to kb
                    elif u2=="2":
                        print(f"{value} TeraByte is equal to {d.mb_to_kb(mb)} KiloByte")
                    #if user want tb to gb
                    elif u2=="3":
                        print(f"{value} TeraByte is equal to {d.mb_to_gb(mb)} Gigabyte")
                    #if user want tb to tb
                    elif u2=="4":
                        print(f"{value} TeraaByte is equal to {value} TegaByte")
            elif u2=="5":
                print("thank you for visit")
                break
    
            else:
                print("please select valid choice")
        elif u1=="5":
            print("thank you for visit")
            break
        else:
            print("please select valid choice")
                
                    
        
    
        
        
