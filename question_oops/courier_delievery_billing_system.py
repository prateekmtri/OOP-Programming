from abc import ABC , abstractmethod

class CourierShipment(ABC):
    
    total_shipments = 0
    def __init__(self , sender_name  , tracking_id , rate_per_kg , weight_kg):
        self.sender_name = sender_name
        self.__tracking_id = tracking_id
        self.rate_per_kg = rate_per_kg
        self.weight_kg = weight_kg
        CourierShipment.total_shipments +=1
        
    def get_tracking_id(self):
        return self.__tracking_id
    
    def set_weight_kg(self , weight_kg):
        if weight_kg > 0:
            self.weight_kg = weight_kg
        else:
            print("Invalid weight! Must be greater than 0.")     
    
    
    @classmethod
    def get_total_shipment(cls):
        return cls.total_shipments
    
    def show_shipment_details(self):
        print("Sender Name:" , self.sender_name)
        print("Tracking ID:", self.get_tracking_id())
        print("Rate Per Kg:" , self.rate_per_kg)
        print("Weight (Kg):", self.weight_kg)
        print("Final : " , self.calculate_shiping_cost())
    
    @abstractmethod
    def calculate_shiping_cost(self):
        pass    
    
class StandardDelivery(CourierShipment):
    def calculate_shiping_cost(self):
        total = self.rate_per_kg * self.weight_kg
        return total
    

class ExpressDelivery(CourierShipment):
    def __init__(self, sender_name, tracking_id, rate_per_kg, weight_kg , express_fee):
        super().__init__(sender_name, tracking_id, rate_per_kg, weight_kg)    
        self.express_fee = express_fee
    def calculate_shiping_cost(self):
        total =  ( self.rate_per_kg * self.weight_kg)  + self.express_fee
        if self.weight_kg >= 10:
            discount = total *10/100
            return total - discount
        else:
            return total
        
    def show_shipment_details(self):
        super().show_shipment_details()
        print("Express fee : " , self.express_fee)
         

class InternationalDelivery(CourierShipment):
    def __init__(self, sender_name, tracking_id, rate_per_kg, weight_kg , customs_fee):
        super().__init__(sender_name, tracking_id, rate_per_kg, weight_kg)         
        self.customs_fee = customs_fee
        
    def calculate_shiping_cost(self):
         total =  ( self.rate_per_kg * self.weight_kg)  + self.customs_fee
         GST = total * 18/100
         
         return total + GST
    
    def show_shipment_details(self):
        super().show_shipment_details()
        print("Custom Fee : " , self.customs_fee) 


obj1 = StandardDelivery("Prateek", 1601, 100, 3)
obj2 = ExpressDelivery("Shivam", 1602, 150, 10, 500)
obj3 = InternationalDelivery("Manish", 1603, 400, 4, 1400)

obj1.set_weight_kg(0)
obj1.set_weight_kg(5)

obj1.show_shipment_details()
print()
obj2.show_shipment_details()
print()
obj3.show_shipment_details()
print()
print("Total Shipments:", CourierShipment.get_total_shipment())             