from abc import ABC , abstractmethod

class VenueBooking(ABC):
    total_booking = 0
    def __init__(self , client_name , booking_id ,rate_per_hour , hours_booked):
        self.client_name = client_name
        self.__booking_id = booking_id
        self.rate_per_hour = rate_per_hour
        self.hours_booked = hours_booked
        VenueBooking.total_booking +=1
        
    def get_booking_id(self):
        return self.__booking_id
    
    def set_hours_booked(self , hour_booked):
        if hour_booked >  0:
            self.hours_booked = hour_booked
                
        else:
            print("Invalid hours! Must be greater than 0.")
            
    @classmethod
    def get_total_bookings(cls):
        return cls.total_booking   
    
    
    def show_booking_details(self):
        print("Client Name: " , self.client_name)
        print("Booking ID: " , self.get_booking_id())
        print("Rate Per Hour: " , self.rate_per_hour)
        print("Hours Booked: " , self.hours_booked)
        print("Final Total: " , self.calculate_venue_cost())
        
    
    
    @abstractmethod
    def calculate_venue_cost(self):
        pass
    
    
class ConferenceRoom(VenueBooking):
    def calculate_venue_cost(self):
        total = self.rate_per_hour * self.hours_booked
        return total
    
class BanquetHall(VenueBooking):
    def __init__(self, client_name, booking_id, rate_per_hour, hours_booked , decoration_fee):
        super().__init__(client_name, booking_id, rate_per_hour, hours_booked)
        self.decoration_fee = decoration_fee
        
    def calculate_venue_cost(self):
        total = ( self.rate_per_hour * self.hours_booked) + self.decoration_fee
        if self.hours_booked >= 6:
            discount = total * 12/100
            return total - discount
        else:
            return total
        
    def show_booking_details(self):
        super().show_booking_details()
        print("Decoration_fee : " , self.decoration_fee)
        

class OpenLawn(VenueBooking):
    def __init__(self, client_name, booking_id, rate_per_hour, hours_booked , lighting_fee):
        super().__init__(client_name, booking_id, rate_per_hour, hours_booked)   
        self.lighting_fee = lighting_fee
        
    def calculate_venue_cost(self):
         total = ( self.rate_per_hour * self.hours_booked) + self.lighting_fee
         GST = total * 18/100
         return total + GST
    
    def show_booking_details(self):
        super().show_booking_details()
        print("Lighting_fee : " , self.lighting_fee)  
        
        
        
        
obj1 = ConferenceRoom("Prateek", 1701, 1500, 2)
obj2 = BanquetHall("Shivam", 1702, 3000, 6, 4000)
obj3 = OpenLawn("Manish", 1703, 5000, 5, 5000)

obj1.set_hours_booked(-4)
obj1.set_hours_booked(4)

obj1.show_booking_details()
print()
obj2.show_booking_details()
print()
obj3.show_booking_details()
print()
print("Total Bookings:", VenueBooking.get_total_bookings())           