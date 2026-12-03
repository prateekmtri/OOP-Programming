from abc import ABC , abstractmethod

class HotelBooking(ABC):
    def __init__(self , guest_name , booking_id , rate_per_night , night_stayed):
        self.guest_name = guest_name
        self.__booking_id = booking_id
        self.rate_per_night = rate_per_night
        self.night_stayed = night_stayed
        
    def get_booking_id(self):
        return self.__booking_id
    
    def set_nights_stayed(self , night_stayed):
        if night_stayed > 0:
            self.night_stayed = night_stayed
        else:
            print("Invalid nights! Must be greater than 0.")
    
    def show_booking_details(self):
        print("Guest Name : ", self.guest_name)
        print("Booking id  : ", self.get_booking_id())
        print("Rate per night : ", self.rate_per_night)
        print("Night stayed : " , self.night_stayed)
        print("Final Bill ", self.calculate_bill())
        
        
            
    @abstractmethod
    def calculate_bill(self):
        pass
    
class StandardRoom(HotelBooking):
    def calculate_bill(self):
        total = self.night_stayed * self.rate_per_night
        return total
    

class DeluxeRoom(HotelBooking):
    def __init__(self, guest_name, booking_id, rate_per_night, night_stayed , breakFast_fee):
        super().__init__(guest_name, booking_id, rate_per_night, night_stayed)
        self.breakfast_fee = breakFast_fee
        
    def calculate_bill(self):
        total = (self.rate_per_night* self.night_stayed) + self.breakfast_fee
        if self.night_stayed >= 4:
            discount = total*15/100
            return total - discount
        else:
            return total
        
class SuiteRoom(HotelBooking):
    def __init__(self, guest_name, booking_id, rate_per_night, night_stayed , spa_fee):
        super().__init__(guest_name, booking_id, rate_per_night, night_stayed)
        self.spa_fee = spa_fee
        
    def calculate_bill(self):
        total = (self.rate_per_night* self.night_stayed) + self.spa_fee
        tax = total * 18/100
        return total + tax
    
obj1 = StandardRoom("Prateek", 1101, 2000, 2)
obj2 = DeluxeRoom("Shivam", 1102, 3500, 4, 2000)
obj3 = SuiteRoom("Manish", 1103, 6000, 3, 3000)

obj1.set_nights_stayed(-3)
obj1.set_nights_stayed(3)

obj1.show_booking_details()
print()
obj2.show_booking_details()
print()
obj3.show_booking_details()    
        
                
                   
            
            