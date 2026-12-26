from extractor import Extractor
from matcher import Matcher

class BDChecker:

    def __init__(self, calendar_path):
        self.calendar_path = calendar_path
        list_of_people = self.get_calendar()
        self.matcher = self.check_for_birthdays(list_of_people)

    def get_calendar(self):
        extractor = Extractor(self.calendar_path)
        return extractor.get_people()
 
    def check_for_birthdays(self, list_of_people):
        matcher = Matcher(list_of_people)
        matcher.check_birthdays()
        return matcher
    
    def get_people(self):
        return self.matcher.get_people()
    
    def get_birthdays(self):
        return self.matcher.get_birthdays()
    
    def check_if_events_today(self):
        return self.matcher.check_if_events_today()
    
    def get_today(self):
        return self.matcher.get_today()
    
def main(path: str):
    c = BDChecker(path)
    print("people")
    for p in c.get_people():
            print(p.get_name(), p.get_surname(),"--", p.get_date_of_birth(), p.get_age())

    if c.check_if_events_today():
        print("Birthdays today !")
        for person in c.get_birthdays():
            print(person.get_name(), " ", person.get_surname(), " -- ", person.get_date_of_birth(), " ", person.get_age())


if __name__ == "__main__":
    path = "calendar.csv"
    main(path)