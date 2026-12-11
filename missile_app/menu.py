from missile_app.battery import Battery
from missile_app.missile_types import MISSILE_TYPES
from missile_app.exceptions import BatteryError


class Menu:
    def __init__(self):
        self.battery = Battery()

    def run(self):
        while True:
            print("\n=== Missile Battery ===")
            print("1. Show battery")
            print("2. Add missiles")
            print("3. Remove missile by index")
            print("4. Launch missiles")
            print("5. Total war (launch all)")
            print("0. Exit")
            choice = input("Choose: ").strip()

            try:
                if choice == "1":
                    self.show()
                elif choice == "2":
                    self.add()
                elif choice == "3":
                    self.remove()
                elif choice == "4":
                    self.launch()
                elif choice == "5":
                    self.print_results(self.battery.launch_all())
                elif choice == "0":
                    print("Bye")
                    break
                else:
                    print("Invalid choice")
            except (BatteryError, ValueError) as e:
                print(f"Error: {e}")

    def show(self):
        if not self.battery.missiles:
            print("Battery is empty")
        for i, missile in enumerate(self.battery.missiles):
            print(f"[{i}] {missile}")

    def add(self):
        print("Types:", ", ".join(f"{n} ({c}%)" for n, c in MISSILE_TYPES.items()))
        name = input("Missile name: ").strip().lower()
        amount = int(input("Amount: "))
        self.battery.add(name, amount)
        print(f"Added {amount} x {name}")

    def remove(self):
        index = int(input("Index: "))
        removed = self.battery.remove(index)
        print(f"Removed {removed.name}")

    def launch(self):
        name = input("Missile name: ").strip().lower()
        amount = int(input("Amount: "))
        self.print_results(self.battery.launch(name, amount))

    @staticmethod
    def print_results(results):
        if not results:
            print("Nothing to launch")
            return
        for name, hit in results:
            print(f"{name}: {'HIT' if hit else 'MISS'}")
        hits = sum(1 for _, hit in results if hit)
        print(f"{hits}/{len(results)} hits")
