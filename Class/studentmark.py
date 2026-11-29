class Student:
    def __init__(self, name, mark1, mark2):
        self.name = name
        self.mark1 = mark1
        self.mark2 = mark2

    def calculate_total(self):
        total = self.mark1 + self.mark2
        print(total)
    def calculate_average(self):
        result = self.mark1 + self.mark2 /2
        print(result)  

details =  Student("lucksman",63,46)   
details.calculate_total() 
details.calculate_average()    

