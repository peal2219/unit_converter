
import mass as m

def mass():
    unit=['gram','kilogram','quintal','tonne','log-out']
    
    #inpiut function
    def inp():
        try:
            x=float(input("Please Enter The value You Want to convert: "))
            return x
        except:
            print("please enter valid value")
            return inp()
    
    
    
    while True:
        print("")
        c=1
        for i in unit:
            print(c,"-->",i)
            c+=1
        u1=input("Please Select Unit From this List")#first unit
        #if user want to close
        if u1=="5":
            print("Thnak You For Visit")
            break
        #
        elif u1 in "1234":
            u2=input("please select second unit from this list: ")#second unit
            if u2 in "1234":
                value=abs(inp())
                print("")
                #if user want to convert gram to other unit
                if u1=="1":
                    kg=m.g_to_kg(value)
                    if u2=="1":
                        print(f"{value} gram is equal to {m.kg_to_g(kg)} gram")
                    elif u2=="2":
                        print(f"{value} gram is equal to {kg} kilogram")
                    elif u2=="3":
                        print(f"{value} gram is equal to {m.kg_to_q(kg)} quintal")
                    elif u2=="4":
                        print(f"{value} gram is equal to {m.kg_to_t(kg)} tonne")
    
                #if user want to convert koligram into other
                elif u1=="2":
                    
                    if u2=="1":
                        print(f"{value} kilogram is equal to {m.kg_to_g(value)} gram")
                    elif u2=="2":
                        print(f"{value} kilogram is equal to {value} kilogram")
                    elif u2=="3":
                        print(f"{value} kilogram is equal to {m.kg_to_q(value)} quintal")
                    elif u2=="4":
                        print(f"{value} kilogram is equal to {m.kg_to_t(value)} tonne")
    
                #if user want to convert quintal into other
                elif u1=="3":
                    kg=m.q_to_kg(value)
                    if u2=="1":
                        print(f"{value} quintal is equal to {m.kg_to_g(kg)} gram")
                    elif u2=="2":
                        print(f"{value} quintal is equal to {kg} kilogram")
                    elif u2=="3":
                        print(f"{value} quintal is equal to {m.kg_to_q(kg)} quintal")
                    elif u2=="4":
                        print(f"{value} quintal is equal to {m.kg_to_t(kg)} tonne")
    
                #if user want to convert tonne into other
                elif u1=="4":
                    kg=m.t_to_kg(value)
                    if u2=="1":
                        print(f"{value} tonne is equal to {m.kg_to_g(kg)} gram")
                    elif u2=="2":
                        print(f"{value} tonne is equal to {kg} kilogram")
                    elif u2=="3":
                        print(f"{value} tonne is equal to {m.kg_to_q(kg)} quintal")
                    elif u2=="4":
                        print(f"{value} tonne is equal to {m.kg_to_t(kg)} tonne")
            elif u2=="5":
                print("thank you for visit")
                break
    
            else:
                print("Please select proper unit")
    
        else:
            print("please select proper unit")
            
