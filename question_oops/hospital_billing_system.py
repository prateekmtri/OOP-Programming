from abc import ABC , abstractmethod
class HospitalRoom(ABC):
    total_admissions = 0
    
    def __init__(self , patient_name , admission_id , daily_charge ,  days_admitted):
        self.patient_name = patient_name
        self.__admission_id = admission_id
        self.daily_charge = daily_charge
        self.days_admitted = days_admitted
        HospitalRoom.total_admissions +=1
        
    def get_admission_id(self):
        return self.__admission_id
    
    def set_days_admitted(self ,days_admitted ):
        if days_admitted > 0:
            self.days_admitted = days_admitted
        else:
            print("Invalid days! Must be greater than 0.") 
        
    @classmethod
    def get_total_admission(cls):
        return cls.total_admissions
        
    def show_admission_details(self):
        print("Patient Name: " , self.patient_name)
        print("Admission ID: " , self.get_admission_id())
        print("Daily Charge: " , self.daily_charge)
        print("Days Admitted: " , self.days_admitted)
        print("Final : " ,self.calculate_hospital_bill())
            
        
    @abstractmethod
    def calculate_hospital_bill(self):
        pass
    
class GeneralWard(HospitalRoom):
    def calculate_hospital_bill(self):
        total = self.daily_charge  * self.days_admitted 
        return total
    
class PrivateRoom(HospitalRoom):
    def __init__(self, patient_name, admission_id, daily_charge, days_admitted , nursing_fee):
        super().__init__(patient_name, admission_id, daily_charge, days_admitted)  
        self.nursing_fee = nursing_fee
    
    def calculate_hospital_bill(self):
        total = (self.daily_charge  * self.days_admitted) + self.nursing_fee
        if self.days_admitted >=5:
            discount = total * 10/100
            return total - discount
        else:
            return total
    def show_admission_details(self):
        super().show_admission_details()
        print("Nurshing Fee : " , self.nursing_fee)  
    
class ICURoom(HospitalRoom):
    def __init__(self, patient_name, admission_id, daily_charge, days_admitted , equipment_fee):
        super().__init__(patient_name, admission_id, daily_charge, days_admitted) 
        self.equipment_fee = equipment_fee
    def calculate_hospital_bill(self):
        total = (self.daily_charge  * self.days_admitted) + self.equipment_fee
        GST = total * 18/100
        return total + GST
    def show_admission_details(self):
        super().show_admission_details()
        print("Equipment fee : " , self.equipment_fee)
        
obj1 = GeneralWard("Prateek", 1901, 1200, 2)
obj2 = PrivateRoom("Shivam", 1902, 3000, 5, 2000)
obj3 = ICURoom("Manish", 1903, 6000, 3, 4000)

obj1.set_days_admitted(0)
obj1.set_days_admitted(4)

obj1.show_admission_details()
print()
obj2.show_admission_details()
print()
obj3.show_admission_details()
print()
print("Total Admissions:", HospitalRoom.get_total_admission())                      