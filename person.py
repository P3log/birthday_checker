
class Person:

    def __init__(self, name, surname, date_of_birth):
        self.name = name
        self.surname = surname
        self.date_of_birth = date_of_birth
        self.age = None

    def set_name(self, name):
        self.name = name

    def set_surname(self, surname):
        self.surname = surname
    
    def set_date_of_birth(self, dob):
        self.date_of_birth = dob

    def get_name(self):
        return self.name
    
    def get_surname(self):
        return self.surname
    
    def get_date_of_birth(self):
        return self.date_of_birth

    def set_age(self, age):
        self.age = age
    
    def get_age(self):
        return self.age
    
    def display(self):
        return f"{self.name} {self.surname}: {self.age} years old"