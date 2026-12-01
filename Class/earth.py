class Earth:
    def __init__(self, country_name):
        self.country_name = country_name

    def country(self):
        print("We have USA, China, India")


class India(Earth):
    def __init__(self, country_name, continent):
        super().__init__(country_name)
        self.continent = continent

    def ind_india(self):
        print("Unified country is", self.country_name)


# Create an Earth object
sample = Earth("India")
sample.country()

# Create an India object
india1 = India("India", "Asia")
india1.country()
india1.ind_india()
print(india1.continent)