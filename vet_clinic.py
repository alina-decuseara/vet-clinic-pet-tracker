# Veterinary Clinic - keeps track of owners and their pets

# Part 1 - classes
class Pet:
    def __init__(self, name, type_of_pet, age):
        self.name = name
        self.type_of_pet = type_of_pet
        self.age = age


class Owner:
    def __init__(self, name, phone_number):
        self.name = name
        self.phone_number = phone_number
        self.pet_refs = []

    def add_pet(self, pet):
        self.pet_refs.append(pet)

    # Part 4 - display method
    def display(self):
        print("Owner:", self.name, "| Phone:", self.phone_number)
        if len(self.pet_refs) == 0:
            print("  No pets")
        for pet in self.pet_refs:
            print("  Pet:", pet.name, "|", pet.type_of_pet, "| Age:", pet.age)


# Test that the classes work and link together
test_owner = Owner("Mary", "0871234567")
test_owner.add_pet(Pet("Rover", "Dog", 3))
test_owner.display()
print()

# Part 2 - create 3 owners with a loop
owners = []
for i in range(3):
    print("Owner", i + 1)
    name = input("Enter owner name: ")
    phone = input("Enter phone number: ")
    owners.append(Owner(name, phone))

# Part 3 - add pets to each owner
for owner in owners:
    num_pets = int(input("How many pets does " + owner.name + " have? "))
    for i in range(num_pets):
        pet_name = input("  Pet name: ")
        pet_type = input("  Type of pet: ")
        pet_age = int(input("  Age: "))
        owner.add_pet(Pet(pet_name, pet_type, pet_age))

# Part 4 - display every owner
print()
for owner in owners:
    owner.display()

# Part 5 - find the oldest dog and the oldest cat
oldest_dog = None
oldest_cat = None

for owner in owners:
    for pet in owner.pet_refs:
        if pet.type_of_pet.lower() == "dog":
            if oldest_dog is None or pet.age > oldest_dog.age:
                oldest_dog = pet
        elif pet.type_of_pet.lower() == "cat":
            if oldest_cat is None or pet.age > oldest_cat.age:
                oldest_cat = pet

print()
if oldest_dog is None or oldest_cat is None:
    print("Need at least one dog and one cat to compare.")
else:
    print("Oldest dog:", oldest_dog.name, "age", oldest_dog.age)
    print("Oldest cat:", oldest_cat.name, "age", oldest_cat.age)
    if oldest_dog.age > oldest_cat.age:
        print("dogs live longer")
    elif oldest_cat.age > oldest_dog.age:
        print("cats live longer")
    else:
        print("dogs and cats are the same age")
