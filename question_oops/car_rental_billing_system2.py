from abc import ABC , abstractmethod
class CarRental(ABC):
    total_rental = 0
    def __init__(self , customer_name , rental_id , daily_rate , rental_days ):
        self.customer_name = customer_name
        self.__rental_id = rental_id
        self.daily_rate = daily_rate
        self.rental_days = rental_days
        CarRental.total_rental +=1
        
    def get_rental_id(self):
        return self.__rental_id
    
    def set_rental_days(self , rental_days):
        if rental_days > 0:
            self.rental_days = rental_days
        else:
            print("Invalid days! Must be greater than 0.")
            
    @classmethod
    def get_total_rentals(cls):
        return cls.total_rental
    
    def show_rental_details(self):
        print("Customer Name: " , self.customer_name)
        print("Rental ID: " , self.get_rental_id())
        print("Daily Rate: " , self.daily_rate)
        print("Rental Days: " , self.rental_days)
        print("Final : " , self.calculate_rental_cost())
    
    @abstractmethod
    def calculate_rental_cost(self):
        pass
    
class EconomyCar(CarRental):
    def calculate_rental_cost(self):
        total = self.daily_rate * self.rental_days
        return total
    
class SUVRental(CarRental):
    def __init__(self, customer_name, rental_id, daily_rate, rental_days , gps_fee):
        super().__init__(customer_name, rental_id, daily_rate, rental_days) 
        self.gps_fee = gps_fee
    def calculate_rental_cost(self):
        total =  (self.daily_rate * self.rental_days) + self.gps_fee
        if self.rental_days >= 7:
            discount = total*15/100 
            return total - discount
        else:
            return total
        
    def show_rental_details(self):
        super().show_rental_details()
        print("GPS fee : " , self.gps_fee)
        

class LuxuryCar(CarRental):
    def __init__(self, customer_name, rental_id, daily_rate, rental_days , chauffeur_fee):
        super().__init__(customer_name, rental_id, daily_rate, rental_days) 
        self.chauffeur_fee = chauffeur_fee
        
    def calculate_rental_cost(self):
        total =    (self.daily_rate * self.rental_days) + self.chauffeur_fee
        GST = total * 18/100
        return total + GST
    
    def show_rental_details(self):
        super().show_rental_details()
        print("Chauffeur Fee : " , self.chauffeur_fee)
        
        
obj1 = EconomyCar("Prateek", 2001, 1500, 2)
obj2 = SUVRental("Shivam", 2002, 2500, 7, 1500)
obj3 = LuxuryCar("Manish", 2003, 5000, 3, 3000)

obj1.set_rental_days(-3)
obj1.set_rental_days(4)

obj1.show_rental_details()
print()
obj2.show_rental_details()
print()
obj3.show_rental_details()
print()
print("Total Rentals:", CarRental.get_total_rentals())             