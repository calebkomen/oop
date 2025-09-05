class Superhero:
    """A class representing a superhero with unique powers and attributes."""
    
    def __init__(self, name, secret_identity, powers, strength_level, is_alive=True):
        self.name = name
        self.secret_identity = secret_identity
        self.powers = powers  # List of powers
        self.strength_level = strength_level  # Scale of 1-100
        self.is_alive = is_alive
        self._secret_hideout = "Unknown"  # Encapsulated attribute
    
    def use_power(self, power_name):
        """Use a specific power if available"""
        if power_name in self.powers:
            print(f"{self.name} uses {power_name}! ⚡")
            return True
        else:
            print(f"{self.name} doesn't have the power: {power_name}")
            return False
    
    def fight_villain(self, villain_strength):
        """Engage in combat with a villain"""
        if not self.is_alive:
            print(f"{self.name} cannot fight - they're not alive! 💀")
            return False
        
        if self.strength_level > villain_strength:
            print(f"{self.name} defeats the villain! 🎉")
            return True
        else:
            print(f"{self.name} is defeated by the villain! 😵")
            self.strength_level -= 10
            if self.strength_level <= 0:
                self.is_alive = False
            return False
    
    def train(self, hours):
        """Increase strength through training"""
        strength_gain = hours * 2
        self.strength_level += strength_gain
        print(f"{self.name} trained for {hours} hours! Strength +{strength_gain} 💪")
    
    # Getter and setter for encapsulated attribute
    def get_hideout(self):
        return self._secret_hideout
    
    def set_hideout(self, location):
        if isinstance(location, str) and len(location) > 0:
            self._secret_hideout = location
            print(f"Hideout location updated! 🔒")
        else:
            print("Invalid hideout location!")
    
    def __str__(self):
        status = "Alive" if self.is_alive else "Deceased"
        return f"{self.name} ({self.secret_identity}) - Powers: {', '.join(self.powers)} - Strength: {self.strength_level} - Status: {status}"


# Inheritance: Superhero with Tech Gadgets
class TechHero(Superhero):
    """A superhero who uses advanced technology"""
    
    def __init__(self, name, secret_identity, powers, strength_level, gadgets, energy_level=100):
        super().__init__(name, secret_identity, powers, strength_level)
        self.gadgets = gadgets  # List of gadgets
        self.energy_level = energy_level
    
    def use_gadget(self, gadget_name):
        """Use a specific gadget"""
        if gadget_name in self.gadgets:
            if self.energy_level >= 10:
                self.energy_level -= 10
                print(f"{self.name} uses {gadget_name}! Energy: {self.energy_level}% 🔋")
                return True
            else:
                print(f"Not enough energy to use {gadget_name}! ⚠️")
                return False
        else:
            print(f"{self.name} doesn't have the gadget: {gadget_name}")
            return False
    
    def recharge(self):
        """Recharge energy levels"""
        self.energy_level = 100
        print(f"{self.name} is fully recharged! ⚡")
    
    def __str__(self):
        base_info = super().__str__()
        return f"{base_info} - Gadgets: {', '.join(self.gadgets)} - Energy: {self.energy_level}%"


# Inheritance: Mutant Superhero
class MutantHero(Superhero):
    """A superhero with genetic mutations"""
    
    def __init__(self, name, secret_identity, powers, strength_level, mutation_level):
        super().__init__(name, secret_identity, powers, strength_level)
        self.mutation_level = mutation_level  # Scale of 1-10
    
    def mutate(self):
        """Trigger a mutation that increases powers"""
        if self.mutation_level < 10:
            self.mutation_level += 1
            self.strength_level += 15
            print(f"{self.name} mutates! Mutation level: {self.mutation_level} 🧬")
            print("Strength increased significantly! 💥")
        else:
            print(f"{self.name} has reached maximum mutation level!")
    
    def use_power(self, power_name):
        """Override parent method - mutants use powers more effectively"""
        if power_name in self.powers:
            effectiveness = 1 + (self.mutation_level * 0.1)  # 10% bonus per mutation level
            print(f"{self.name} uses {power_name} with {effectiveness:.1f}x effectiveness! 🌟")
            return True
        else:
            print(f"{self.name} doesn't have the power: {power_name}")
            return False