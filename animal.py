class Animal:
    """Base class for all animals"""
    
    def __init__(self, name, habitat):
        self.name = name
        self.habitat = habitat
    
    def move(self):
        """Base move method - to be overridden by subclasses"""
        print(f"{self.name} moves in some way.")
    
    def speak(self):
        """Base speak method"""
        print(f"{self.name} makes a sound.")


class Bird(Animal):
    """Bird class that inherits from Animal"""
    
    def __init__(self, name, habitat, wing_span):
        super().__init__(name, habitat)
        self.wing_span = wing_span
    
    def move(self):
        """Birds fly!"""
        print(f"{self.name} is flying with {self.wing_span}cm wingspan! 🕊️")
    
    def speak(self):
        """Birds chirp"""
        print(f"{self.name} chirps melodiously! 🎵")


class Fish(Animal):
    """Fish class that inherits from Animal"""
    
    def __init__(self, name, habitat, fin_count):
        super().__init__(name, habitat)
        self.fin_count = fin_count
    
    def move(self):
        """Fish swim!"""
        print(f"{self.name} is swimming gracefully with {self.fin_count} fins! 🐟")
    
    def speak(self):
        """Fish don't make audible sounds"""
        print(f"{self.name} bubbles quietly... 💭")


class Cheetah(Animal):
    """Cheetah class that inherits from Animal"""
    
    def __init__(self, name, habitat, top_speed):
        super().__init__(name, habitat)
        self.top_speed = top_speed
    
    def move(self):
        """Cheetahs run very fast!"""
        print(f"{self.name} is running at {self.top_speed} km/h! 🐆")
    
    def speak(self):
        """Cheetahs roar"""
        print(f"{self.name} lets out a powerful roar! 🦁")


class Snake(Animal):
    """Snake class that inherits from Animal"""
    
    def __init__(self, name, habitat, length):
        super().__init__(name, habitat)
        self.length = length
    
    def move(self):
        """Snakes slither"""
        print(f"{self.name} is slithering silently ({self.length}cm long)! 🐍")
    
    def speak(self):
        """Snakes hiss"""
        print(f"{self.name} hisses menacingly! 🐍")


# Demonstration function showing polymorphism
def demonstrate_movement(animals):
    """Demonstrate polymorphism by making all animals move"""
    print("\n" + "="*50)
    print("POLYMORPHISM DEMONSTRATION: MOVEMENT 🎭")
    print("="*50)
    
    for animal in animals:
        animal.move()
        animal.speak()
        print("-" * 30)


# Main program to test everything
if __name__ == "__main__":
    print("SUPERHERO DEMONSTRATION 🦸")
    print("="*40)
    
    # Create different types of superheroes
    superman = Superhero("Superman", "Clark Kent", ["Flight", "Super Strength", "Heat Vision"], 95)
    iron_man = TechHero("Iron Man", "Tony Stark", ["Flight", "Weapons Systems"], 85, 
                       ["Repulsors", "Jarvis AI", "Nanotech Suit"])
    wolverine = MutantHero("Wolverine", "Logan", ["Healing", "Enhanced Senses", "Adamantium Claws"], 90, 8)
    
    # Demonstrate superhero actions
    print(superman)
    superman.use_power("Flight")
    superman.fight_villain(80)
    superman.train(5)
    print()
    
    print(iron_man)
    iron_man.use_gadget("Repulsors")
    iron_man.use_power("Flight")
    iron_man.use_gadget("Jarvis AI")
    print()
    
    print(wolverine)
    wolverine.use_power("Healing")
    wolverine.mutate()
    wolverine.use_power("Adamantium Claws")
    print()
    
    # Demonstrate polymorphism with animals
    animals = [
        Bird("Eagle", "Mountains", 200),
        Fish("Goldfish", "Pond", 5),
        Cheetah("Chester", "Savannah", 120),
        Snake("Python", "Jungle", 300)
    ]
    
    demonstrate_movement(animals)
    
    # Additional polymorphism example
    print("\nPOLYMORPHISM WITH SUPERHERO MOVEMENT:")
    print("="*40)
    
    # Even superheroes can have move methods!
    class FlyingHero(Superhero):
        def move(self):
            print(f"{self.name} soars through the sky! 🚀")
    
    class RunningHero(Superhero):
        def move(self):
            print(f"{self.name} runs at super speed! 💨")
    
    class TeleportingHero(Superhero):
        def move(self):
            print(f"{self.name} teleports instantly! ✨")
    
    # Create heroes with different movement styles
    heroes = [
        FlyingHero("Superman", "Clark Kent", ["Flight"], 95),
        RunningHero("Flash", "Barry Allen", ["Super Speed"], 88),
        TeleportingHero("Nightcrawler", "Kurt Wagner", ["Teleportation"], 82)
    ]
    
    for hero in heroes:
        hero.move()