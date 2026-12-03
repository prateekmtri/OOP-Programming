from abc import ABC , abstractmethod

class FlightBooking(ABC):
    def __init__(self , passenger_name , booking_id , base_fare , seats_booked):
        self.passenger_name = passenger_name
        self.__booking_id = booking_id
        self.base_fare = base_fare
        self.seats_booked = seats_booked
    
    def get_booking_id(self):
        return self.__booking_id
    
    def set_seats_booked(self , seats_booked):
        if seats_booked > 0:
            self.seats_booked = seats_booked
        else:
            print("Invalid seats! Must be greater than 0.")
            
    def show_booking_details(self):
        print("Passenger Name:" , self.passenger_name)
        print("Booking ID:" , self.get_booking_id())
        print("Base Fare:" , self.base_fare)
        print("Seats Booked:" , self.seats_booked)
        print("Final : " , self.calculate_ticket_cost())
        
    @abstractmethod
    def calculate_ticket_cost(self):
        pass
    
class EconomyClass(FlightBooking):
    def calculate_ticket_cost(self):
        total = self.base_fare * self.seats_booked
        return total
    

class BusinessClass(FlightBooking):
    def __init__(self, passenger_name, booking_id, base_fare, seats_booked , lounge_fee):
        super().__init__(passenger_name, booking_id, base_fare, seats_booked)
        self.lounge_fee  = lounge_fee
        
    def calculate_ticket_cost(self):
        total = (self.base_fare * self.seats_booked) + self.lounge_fee
        if self.seats_booked >= 3:
            discount = total * 10/100
            return total - discount
        else:
            return total


class FirstClass(FlightBooking):
    def __init__(self, passenger_name, booking_id, base_fare, seats_booked , chauffeur_fee):
        super().__init__(passenger_name, booking_id, base_fare, seats_booked)                  
        self.chauffeur_fee = chauffeur_fee
    def calculate_ticket_cost(self):
        total = (self.base_fare * self.seats_booked) + self.chauffeur_fee
        tax = total * 15/100
        return total + tax
    
obj1 = EconomyClass("Prateek", 1201, 4500, 1)
obj2 = BusinessClass("Shivam", 1202, 8000, 3, 2000)
obj3 = FirstClass("Manish", 1203, 15000, 2, 4000)

obj1.set_seats_booked(-1)
obj1.set_seats_booked(2)

obj1.show_booking_details()
print()
obj2.show_booking_details()
print()
obj3.show_booking_details()            
        
        