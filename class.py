# Base class: Smartphone
class Smartphone:
    def __init__(self, brand, model, battery_life):
        self.brand = brand
        self.model = model
        self.battery_life = battery_life  # in hours
        self.is_on = False

    def power_on(self):
        if not self.is_on:
            self.is_on = True
            print(f"{self.brand} {self.model} is now ON 🔋")
        else:
            print(f"{self.brand} {self.model} is already ON.")

    def power_off(self):
        if self.is_on:
            self.is_on = False
            print(f"{self.brand} {self.model} is now OFF ❌")
        else:
            print(f"{self.brand} {self.model} is already OFF.")

    def check_battery(self):
        print(f"Battery life remaining: {self.battery_life} hours.")

# Derived class: GamingSmartphone (Inheritance + Polymorphism)
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, battery_life, cooling_system):
        super().__init__(brand, model, battery_life)
        self.cooling_system = cooling_system

    # Overriding check_battery() (Polymorphism)
    def check_battery(self):
        print(f"[GAMING MODE] Battery: {self.battery_life} hours left ⚡")

    def start_game(self, game_name):
        if self.is_on:
            print(f"Launching {game_name} on {self.brand} {self.model} 🎮")
        else:
            print(f"Turn ON your {self.brand} {self.model} before gaming!")

# Example usage
phone1 = Smartphone("Apple", "iPhone 15", 20)
gaming_phone = GamingSmartphone("Asus", "ROG Phone 7", 15, "Liquid Cooling")

phone1.power_on()
phone1.check_battery()

gaming_phone.power_on()
gaming_phone.check_battery()
gaming_phone.start_game("PUBG Mobile")
