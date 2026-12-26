from person import Person

class Extractor:

    def __init__(self, calendar_path):
        self.calendar_path = calendar_path
        self.people = []
        self.read_calendar()
    
    def read_calendar(self):
        try:
            f = open(self.calendar_path, "r")
            raw_calendar = f.readlines()
            for line in raw_calendar:
                name, surname, date_of_birth = self.extract(line)
                person = Person(name, surname, date_of_birth)
                self.people.append(person)

        except FileNotFoundError:
            raise Exception("The calendar could not be found")
        finally:
            f.close()

    def extract(self, line):
        if line[len(line)-1] == '\n':
            line = line[:-1] # remove the '\n' character
        fields = line.split(";")
        return fields[0].strip(), fields[1].strip(), fields[2].strip()
    
    def get_people(self):
        return self.people

        
    