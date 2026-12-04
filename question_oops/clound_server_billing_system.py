from  abc import ABC , abstractmethod

class CloudServer(ABC):
    def __init__(self , client_name , server_id , rate_per_hour , hour_used):
        self.client_name = client_name
        self.__server_id = server_id
        self.rate_per_hour = rate_per_hour
        self.hour_used = hour_used
        
    def get_server_id(self):
        return self.__server_id
    
    def set_hour_used(self , hour_used):
        if hour_used > 0:
            self.hour_used = hour_used
        else:
            print("Invalid hours! Must be greater than 0.")
            
            
    def show_server_details(self):
        print("Client name : " , self.client_name)
        print("Server Id : ", self.get_server_id())        
        print("Rate per Hour : " , self.rate_per_hour)
        print("Hours used : ", self.hour_used)
        print("Final Total : " , self.calculate_bill())    
        
    @abstractmethod      
    def calculate_bill(self):
        pass 

class SharedServer(CloudServer):
    def calculate_bill(self):
        total = self.rate_per_hour * self.hour_used
        return total
    
    
class DedicatedServer(CloudServer):
    def __init__(self, client_name, server_id, rate_per_hour, hour_used , backup_fee):
        super().__init__(client_name, server_id, rate_per_hour, hour_used)
        self.backup_fee = backup_fee
        
    def calculate_bill(self):
        total = (self.rate_per_hour * self.hour_used) + self.backup_fee
        if self.hour_used >=  100:
            discount = total * 12/100
            return total - discount
        else:
            return total
        
class GPUServer(CloudServer):
    def __init__(self, client_name, server_id, rate_per_hour, hour_used , cooling_fee):
        super().__init__(client_name, server_id, rate_per_hour, hour_used) 
        self.cooling_fee = cooling_fee
        
    def calculate_bill(self):
         total = (self.rate_per_hour * self.hour_used) + self.cooling_fee
         tax = total * 18/100
         return total + tax
     
     
obj1 = SharedServer("Prateek", 1301, 20, 50)
obj2 = DedicatedServer("Shivam", 1302, 50, 120, 1000)
obj3 = GPUServer("Manish", 1303, 100, 40, 1500)

obj1.set_hour_used(-10)
obj1.set_hour_used(60)

obj1.show_server_details()
print()
obj2.show_server_details()
print()
obj3.show_server_details()     
                               