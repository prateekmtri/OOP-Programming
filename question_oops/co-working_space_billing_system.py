from abc import ABC , abstractmethod

class WorkspaceBooking(ABC):
    total_booking = 0
    def __init__(self , member_name , booking_id , rate_per_day , days_booked):
        self.member_name = member_name
        self.__booking_id = booking_id
        self.rate_per_day = rate_per_day
        self.days_booked = days_booked
        WorkspaceBooking.total_booking +=1
        
    def get_booking_id(self):
        return self.__booking_id
    
    def set_day_booked(self , days_booked):
        if days_booked > 0:
            self.days_booked = days_booked
        else:
            print("Invalid days! Must be greater than 0.")        
            
    @classmethod
    def get_total_booking(cls):
        return cls.total_booking
    
    def show_booking_details(self):
        print("Member Name: " , self.member_name)
        print("Booking ID: " , self.get_booking_id())
        print("Rate Per Day: " , self.rate_per_day)
        print("Days Booked: " , self.days_booked)
        print("Final Total: " , self.calculate_bill())   
        
        
    @abstractmethod
    def calculate_bill(self):
        pass        
    
    
class HotDesk(WorkspaceBooking):
    def calculate_bill(self):
        total = self.rate_per_day * self.days_booked
        return total
    
class DedicatedDesk(WorkspaceBooking):
    def __init__(self, member_name, booking_id, rate_per_day, days_booked , locker_fee):
        super().__init__(member_name, booking_id, rate_per_day, days_booked)    
        self.locker_fee = locker_fee
        
    def calculate_bill(self):
        total = (self.rate_per_day * self.days_booked) + self.locker_fee
        if self.days_booked >= 15:
            discount = total*10/100
            return total - discount
        else:
            return total
        
    def show_booking_details(self):
        super().show_booking_details()
        print("Locker fee :" , self.locker_fee)
        

class PrivateCabin(WorkspaceBooking):
    def __init__(self, member_name, booking_id, rate_per_day, days_booked , meeting_room_fee):
        super().__init__(member_name, booking_id, rate_per_day, days_booked) 
        self.meeting_room_fee = meeting_room_fee
    
    def calculate_bill(self):
        total = (self.rate_per_day * self.days_booked) + self.meeting_room_fee
        GST = total *18/100
        return total + GST
    
    def show_booking_details(self):
        super().show_booking_details()    
        print("Meeting Room Fee " , self.meeting_room_fee)      
        
        
obj1 = HotDesk("Prateek", 1801, 500, 5)
obj2 = DedicatedDesk("Shivam", 1802, 800, 15, 1000)
obj3 = PrivateCabin("Manish", 1803, 2000, 5, 2000)

obj1.set_day_booked(-2)
obj1.set_day_booked(10)

obj1.show_booking_details()
print()
obj2.show_booking_details()
print()
obj3.show_booking_details()
print()
print("Total Bookings:", WorkspaceBooking.get_total_booking())             