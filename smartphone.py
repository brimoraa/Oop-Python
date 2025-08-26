# Parent Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"Brand: {self.brand}, Model: {self.model}"

# Child Class inheriting from Device
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)   # calling parent constructor
        self.storage = storage
        self.battery = battery

    def charge(self, percent):
        self.battery += percent
        if self.battery > 100:
            self.battery = 100
        return f"{self.model} charged to {self.battery}% 🔋"

    def install_app(self, app_name):
        return f"Installing {app_name} on {self.model} 📱"

# Example Usage
phone1 = Smartphone("Samsung", "Galaxy S23", "256GB", 75)
print(phone1.device_info())         # Inherited method
print(phone1.charge(10))            # Child method
print(phone1.install_app("WhatsApp"))
