# parent class
class Academy:
    def __init__(self, name , id_no):
        self.name = name
        self.id_no = id_no
        
    def get_name(self):
        print("Name:", self.name)
        
    def get_id(self):
        print("ID_NO:",self.id_no)
        


# child class
class Coaches(Academy):
    def __init__(self):
        # TODO - get coach name and pass it to parent
        # TODO - get section name & subject and assign it to child class
        pass

    def get_section_name(self):
        # TODO - print section name
        pass

    def show_subject(self):
        # TODO - print what they are teaching
        pass


class Students(Academy):
    def __init__(self):
        # TODO - get student name and pass it to parent
        # TODO - get section name and assign it to child class
        pass

    def get_section_name(self):
        # TODO - print section name
        pass












