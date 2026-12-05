from abc import ABC , abstractmethod

class CourseSubscription(ABC):
    
    total_subscriptions = 0
    def __init__(self , student_name , subscription_id ,  fee_per_course , courses_enrolled):
        self.student_name = student_name
        self.__subscription_id = subscription_id
        self.fee_per_course = fee_per_course
        self.courses_enrolled = courses_enrolled
        CourseSubscription.total_subscriptions +=1
        
    def get_sbscription_id(self):
        return self.__subscription_id
    
    def set_course_endrolled(self , course_enrolled):
        if course_enrolled > 0:
            self.courses_enrolled = course_enrolled
        else:
            print("Invalid courses! Must be greater than 0.")
            
    @classmethod
    def get_total_subscription(cls):
        return cls.total_subscriptions
    
    def show_subscription_details(self):
        print("Student Name:" ,self.student_name)
        print("Subscription ID:", self.get_sbscription_id())
        print("Fee Per Course:" , self.fee_per_course)
        print("Courses Enrolled : " , self.courses_enrolled)
        print("Final Total : " , self.calculate_total_fee())
        
        
    @abstractmethod
    def calculate_total_fee(self):
        pass   
    
class SelfPacedPlan(CourseSubscription):
    def calculate_total_fee(self):
        total = self.fee_per_course * self.courses_enrolled
        return total
    

class MentorshipPlan(CourseSubscription):
    def __init__(self, student_name, subscription_id, fee_per_course, courses_enrolled , mentor_fee):
        super().__init__(student_name, subscription_id, fee_per_course, courses_enrolled)   
        self.mentor_fee = mentor_fee     
    
    def calculate_total_fee(self):
        total =  (self.fee_per_course * self.courses_enrolled)  +  self.mentor_fee
        if self.courses_enrolled >= 4:
            discount = total * 15/100
            return total - discount
        else:
            return total
    
    def show_subscription_details(self):
        super().show_subscription_details()
        print("Mentor fee : " , self.mentor_fee)    


class BootcampPlan(CourseSubscription):
    def __init__(self, student_name, subscription_id, fee_per_course, courses_enrolled , certification_fee):
        super().__init__(student_name, subscription_id, fee_per_course, courses_enrolled)  
        self.certification_fee = certification_fee
        
    def calculate_total_fee(self):
        total =    (self.fee_per_course * self.courses_enrolled) + self.certification_fee
        GST = total * 18/100
        return total + GST
    
    def show_subscription_details(self):
        super().show_subscription_details()
        print("Certification Fee : " , self.certification_fee)
        

obj1 = SelfPacedPlan("Prateek", 1501, 1500, 1)
obj2 = MentorshipPlan("Shivam", 1502, 2000, 4, 2000)
obj3 = BootcampPlan("Manish", 1503, 3000, 2, 1500)

obj1.set_course_endrolled(-2)
obj1.set_course_endrolled(3)

obj1.show_subscription_details()
print()
obj2.show_subscription_details()
print()
obj3.show_subscription_details()
print()
print("Total Subscriptions:", CourseSubscription.get_total_subscription())        