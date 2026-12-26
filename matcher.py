from person import Person
from datetime import date

class Matcher:

    def __init__(self, people):
        self.people = people
        self.birthdays = []
        self.date = date.today()

    def get_today(self):
         return self.date
    
    def get_day_and_month(self, person: Person) -> str:
        person_dob = person.get_date_of_birth().split("/")
        person_dob = person_dob[0] + "/" + person_dob[1] 
        return person_dob
         

    def check_if_birthday(self, person: Person) -> bool:
        current_day_and_month = self.date.strftime("%d/%m")
        person_date_of_b = self.get_day_and_month(person)
        if person_date_of_b == current_day_and_month:
                return True
        return False

    def check_birthdays(self):
        for person in self.people:
            person.set_age(self.calculate_age(person))
            if self.check_if_birthday(person):
                self.birthdays.append(person)

    def check_if_events_today(self):
         return len(self.birthdays) > 0
    
    def get_birthdays(self):
         return self.birthdays

    def extract_person_date(self, person):
         dob = person.get_date_of_birth().split("/")
         return int(dob[0]), int(dob[1]), int(dob[2]) # day, month, year

    def calculate_age(self, person):
        p_day, p_month, p_year = self.extract_person_date(person)
        day = p_day - int(self.date.strftime("%d"))
        month = p_month - int(self.date.strftime("%m"))
        year = int(self.date.strftime("%Y")) - p_year
        if month == 0:
             if day > 0:
                  year -= 1
        elif month > 0:
             year -= 1
        return year
    
    def get_people(self):
         return self.people