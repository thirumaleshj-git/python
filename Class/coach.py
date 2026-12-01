# Parent class
class Academy:
    def __init__(self, name, id_no):
        self.name = name
        self.id_no = id_no

    def get_name(self):
        print(self.name)

    def get_id(self):
        print(self.id_no)


# Child class
class Coaches(Academy):
    def __init__(self, name, id_no, section_name, subject):
        super().__init__(name, id_no)
        self.section_name = section_name
        self.subject = subject

    def get_section_name(self):
        print(self.section_name)

    def show_subject(self):
        print(self.subject)


class Students(Academy):
    def __init__(self, name, id_no, section_name):
        super().__init__(name, id_no)
        self.section_name = section_name

    def get_section_name(self):
        print(self.section_name)


# Create a coach object
coach1 = Coaches("Jeeva", 101, "Python Section", "Python")
coach1.get_name()
coach1.get_id()
coach1.get_section_name()
coach1.show_subject()

# Create a student object
student1 = Students("Arun", 201, "Python Section")
student1.get_name()
student1.get_id()
student1.get_section_name()