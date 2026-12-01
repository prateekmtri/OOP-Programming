from abc import ABC , abstractmethod

class CarRental(ABC):
    def __init__(self , customer_name , rental_id , rate_per_day , days_rented):
        self.customer_name = customer_name
        self.__rental_id = rental_id
        self.rate_per_day = rate_per_day
        self.day_rented = days_rented
        
    def get_rental_id(self):
        return self.__rental_id
    
    def set_days_rented(self , days_rented):
        if days_rented > 0:
            self.day_rented = days_rented
        else:
            print("Invalid days ! Must be greater that 0 ")
    
    def show_rental_details(self):
        print("Customer Name : " ,self.customer_name )
        print("Rental Id : ", self.get_rental_id())
        print("Rate per day : ",self.rate_per_day )
        print("Day rented : ", self.day_rented)
        print("Final Total : ", self.calculate_rental_cost())
        
        
        
    @abstractmethod
    def calculate_rental_cost(self):
        pass   
    
class EconomyCar(CarRental):
    def calculate_rental_cost(self):
        total = self.rate_per_day * self.day_rented
        return total
    
class LuxuryCar(CarRental):
    def __init__(self, customer_name, rental_id, rate_per_day, days_rented , driver_fee):
        super().__init__(customer_name, rental_id, rate_per_day, days_rented)
        self.driver_fee = driver_fee
     
    def calculate_rental_cost(self):
        total = (self.rate_per_day*self.day_rented) + self.driver_fee
        if self.day_rented >= 5:
            discount = total * 10/100
            return total - discount
        else:
            return total

class SUVRental(CarRental):
    def __init__(self, customer_name, rental_id, rate_per_day, days_rented , insurance_fee):
        super().__init__(customer_name, rental_id, rate_per_day, days_rented) 
        self.insurance_fee = insurance_fee
    def calculate_rental_cost(self):
         total = (self.rate_per_day*self.day_rented) + self.insurance_fee
         tax = total * 12/100
         return total + tax
     
     
obj1 = EconomyCar("Prateek", 1001, 1200, 3)
obj2 = LuxuryCar("Shivam", 1002, 4000, 5, 2500)
obj3 = SUVRental("Manish", 1003, 2500, 4, 1500)

obj1.set_days_rented(0)
obj1.set_days_rented(4)

obj1.show_rental_details()
print()
obj2.show_rental_details()
print()
obj3.show_rental_details()     
               
                 
    
             