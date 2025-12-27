class PG:
    def __init__(self, name, location, rent):
        self.name = name
        self.location = location
        self.__rent = rent

    def show_rent(self):
        return self.__rent

    def update_rent(self, new_rent):
        if new_rent > 0:
            self.__rent = new_rent
        else:
            print("Invalid rent amount")


class BoysPG(PG):
    def pg_type(self):
        return "Boys PG"


class GirlsPG(PG):
    def pg_type(self):
        return "Girls PG"


class FamilyPG(PG):
    def pg_type(self):
        return "Family PG"


pg1 = BoysPG("Shree PG", "Ahmedabad", 6000)
pg2 = GirlsPG("Laxmi PG", "Rajkot", 6500)
pg3 = FamilyPG("Om PG", "Surat", 9000)

print("Encapsulation Advantage:")
print(pg1.name, "-", pg1.location)
print("Rent:", pg1.show_rent())

pg1.update_rent(6500)
print("Updated Rent:", pg1.show_rent())

print("\nPolymorphism Advantage:")
print(pg1.pg_type())
print(pg2.pg_type())
print(pg3.pg_type())
