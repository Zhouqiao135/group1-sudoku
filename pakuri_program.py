class Pakuri:
    def __init__(self, species):
        self.species = species
        self.attack = (len(species) * 7) + 9
        self.defense = (len(species) * 5) + 17
        self.speed = (len(species) * 6) + 13

    def get_species(self):
        return self.species

    def get_attack(self):
        return self.attack

    def get_defense(self):
        return self.defense

    def get_speed(self):
        return self.speed

    def set_attack(self, new_attack):
        self.attack = new_attack

    def evolve(self):
        self.attack *= 2
        self.defense *= 4
        self.speed *= 3







class Pakudex:
    def __init__(self, capacity=20):
        self.capacity = capacity
        self.pakuri_list = []

    def get_size(self):
        return len(self.pakuri_list)

    def get_capacity(self):
        return self.capacity

    def get_species_array(self):
        if len(self.pakuri_list) == 0:
            return None
        return [p.get_species() for p in self.pakuri_list]

    def get_stats(self, species):
        for p in self.pakuri_list:
            if p.get_species() == species:
                return [p.get_attack(), p.get_defense(), p.get_speed()]
        return None

    def sort_pakuri(self):
        self.pakuri_list.sort(key=lambda p: p.get_species())

    def add_pakuri(self, species):
        if len(self.pakuri_list) >= self.capacity:
            return False

        for p in self.pakuri_list:
            if p.get_species() == species:
                return False

        new_pakuri = Pakuri(species)
        self.pakuri_list.append(new_pakuri)
        return True

    def evolve_species(self, species):
        for p in self.pakuri_list:
            if p.get_species() == species:
                p.evolve()
                return True
        return False








def main():
    print("Welcome to Pakudex: Tracker Extraordinaire!")

    while True:
        capacity_input = input("Enter max capacity of the Pakudex: ")
        try:
            capacity = int(capacity_input)
            if capacity > 0:
                break
            else:
                print("Please enter a valid size.")
        except ValueError:
            print("Please enter a valid size.")

    pakudex = Pakudex(capacity)
    print(f"The Pakudex can hold {capacity} species of Pakuri.")

    while True:
        print("\nPakudex Main Menu")
        print("-----------------")
        print("1. List Pakuri")
        print("2. Show Pakuri")
        print("3. Add Pakuri")
        print("4. Evolve Pakuri")
        print("5. Sort Pakuri")
        print("6. Exit")

        choice = input("\nWhat would you like to do? ")

        if choice == '1':
            species_array = pakudex.get_species_array()
            if species_array is None:
                print("No Pakuri in Pakudex yet!")
            else:
                print("Pakuri In Pakudex:")
                for i, species in enumerate(species_array, start=1):
                    print(f"{i}. {species}")

        elif choice == '2':
            species = input("Enter the name of the species to display: ")
            stats = pakudex.get_stats(species)
            if stats is None:
                print("Error: No such Pakuri!")
            else:
                print(f"\nSpecies: {species}")
                print(f"Attack: {stats[0]}")
                print(f"Defense: {stats[1]}")
                print(f"Speed: {stats[2]}")

        elif choice == '3':
            if pakudex.get_size() >= pakudex.get_capacity():
                print("Error: Pakudex is full!")
            else:
                species = input("Enter the name of the species to add: ")
                if species in (pakudex.get_species_array() or []):
                    print("Error: Pakudex already contains this species!")
                else:
                    success = pakudex.add_pakuri(species)
                    if success:
                        print(f"Pakuri species {species} successfully added!")
                    else:
                        print("Error: Pakudex is full!")

        elif choice == '4':
            species = input("Enter the name of the species to evolve: ")
            success = pakudex.evolve_species(species)
            if success:
                print(f"{species} has evolved!")
            else:
                print("Error: No such Pakuri!")

        elif choice == '5':
            pakudex.sort_pakuri()
            print("Pakuri have been sorted!")

        elif choice == '6':
            print("Thanks for using Pakudex! Bye!")
            break

        else:
            print("Unrecognized menu selection!")


if __name__ == '__main__':
    main()