from abc import ABC, abstractmethod


class GymMembership(ABC):
    # NEW CONCEPT 1: Class Attribute (shared across all objects)
    total_members = 0

    def __init__(self, member_name, member_id, monthly_fee, months):
        self.member_name = member_name
        self.__member_id = member_id
        self.monthly_fee = monthly_fee
        self.months = months
        # Increment the shared counter every time a new member is created
        GymMembership.total_members += 1

    def get_member_id(self):
        return self.__member_id

    def set_months(self, months):
        if months > 0:
            self.months = months
        else:
            print("Invalid months! Must be greater than 0.")

    # NEW CONCEPT 1 (continued): Class Method to access class data
    @classmethod
    def get_total_members(cls):
        return cls.total_members

    def show_membership_details(self):
        print("Member Name:", self.member_name)
        print("Member ID:", self.get_member_id())
        print("Monthly Fee:", self.monthly_fee)
        print("Months:", self.months)
        print("Final Total:", self.calculate_membership_cost())

    @abstractmethod
    def calculate_membership_cost(self):
        pass


class BasicMembership(GymMembership):
    def calculate_membership_cost(self):
        return self.monthly_fee * self.months


class PersonalTrainingMembership(GymMembership):
    def __init__(self, member_name, member_id, monthly_fee, months, trainer_fee):
        super().__init__(member_name, member_id, monthly_fee, months)
        self.trainer_fee = trainer_fee

    def calculate_membership_cost(self):
        combined_total = (self.monthly_fee * self.months) + self.trainer_fee
        if self.months >= 6:
            discount = combined_total * 10 / 100
            return combined_total - discount
        else:
            return combined_total

    # NEW CONCEPT 2: Method Overriding using super()
    def show_membership_details(self):
        super().show_membership_details()  # Prints the 5 parent lines first
        print("Trainer Fee:", self.trainer_fee)  # Adds the child-specific line


class VIPMembership(GymMembership):
    def __init__(self, member_name, member_id, monthly_fee, months, locker_fee):
        super().__init__(member_name, member_id, monthly_fee, months)
        self.locker_fee = locker_fee

    def calculate_membership_cost(self):
        combined_total = (self.monthly_fee * self.months) + self.locker_fee
        gst = combined_total * 18 / 100
        return combined_total + gst

    # NEW CONCEPT 2: Same overriding pattern for Locker Fee
    def show_membership_details(self):
        super().show_membership_details()
        print("Locker Fee:", self.locker_fee)


# --- Testing the code ---
obj1 = BasicMembership("Prateek", 1401, 1000, 2)
obj2 = PersonalTrainingMembership("Shivam", 1402, 1500, 6, 3000)
obj3 = VIPMembership("Manish", 1403, 2500, 4, 1000)

obj1.set_months(0)
obj1.set_months(3)

obj1.show_membership_details()
print()
obj2.show_membership_details()
print()
obj3.show_membership_details()
print()
print("Total Members Registered:", GymMembership.get_total_members())