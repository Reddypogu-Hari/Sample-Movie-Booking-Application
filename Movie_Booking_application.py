def Singleton(arg):
    L=[]
    def Inner():
        if len(L)==0:
            ob=arg()
            L.append(ob)
        return L[0]
    return Inner      
@Singleton
class movie1():
    def __init__(self):
        self.maxtic=150
    def Booking(self):
        print(f'Available Tickets are: {self.maxtic}')
        count=int(input("Enter the number of tickets:"))
        if 0<count<=self.maxtic:
            self.maxtic=self.maxtic-count
            print("Booked Successfully")
        else:
            print("Invalid Number")
@Singleton
class movie2():
    def __init__(self):
        self.maxtic=200
    def Booking(self):
        print(f'Available Tickets are: {self.maxtic}')
        count=int(input("Enter the number of tickets:"))
        if 0<count<=self.maxtic:
            self.maxtic=self.maxtic-count
            print("Booked Successfully")
        else:
            print("Invalid Number")
@Singleton
class movie3():
    def __init__(self):
        self.maxtic=250
    def Booking(self):
        print(f'Available Tickets are: {self.maxtic}')
        count=int(input("Enter the number of tickets:"))
        if 0<count<=self.maxtic:
            self.maxtic=self.maxtic-count
            print("Booked Successfully")
        else:
            print("Invalid Number")
@Singleton
class movie4():
    def __init__(self):
        self.maxtic=300
    def Booking(self):
        print(f'Available Tickets are: {self.maxtic}')
        count=int(input("Enter the number of tickets:"))
        if 0<count<=self.maxtic:
            self.maxtic=self.maxtic-count
            print("Booked Successfully")
        else:
            print("Invalid Number")
def BMYS():
    print('1) Movie1\n2) Movie2\n3) Movie3 \n4) Movie4')
    choose=int(input("Select the option..."))
    if choose==1:
        obj=movie1()
        obj.Booking()
    elif choose==2:
        obj=movie2()
        obj.Booking()
    elif choose==3:
        obj=movie3()
        obj.Booking()
    elif choose==4:
        obj=movie4()
        obj.Booking()
    else:
        print('Invalid option')
def Paytm():
    print('1) Movie1\n2) Movie2\n3) Movie3')
    choose=int(input("Select the option..."))
    if choose==1:
        obj=movie1()
        obj.Booking()
    elif choose==2:
        obj=movie2()
        obj.Booking()
    elif choose==3:
        obj=movie3()
        obj.Booking()
    elif choose==4:
        obj=movie4()
        obj.Booking()
    else:
        print('Invalid option')
user1=BMYS()
user2=Paytm()
        
        

