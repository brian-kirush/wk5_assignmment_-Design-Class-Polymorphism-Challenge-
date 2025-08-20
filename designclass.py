# Base Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def info(self):
        return f"{self.brand} {self.model}"

# Derived Class (Inheritance)
class Smartphone(Device):
    def __init__(self, brand, model, storage, camera_megapixels):
        super().__init__(brand, model)  # Call parent constructor
        self.storage = storage
        self.camera_megapixels = camera_megapixels

    def take_photo(self):
        print(f"📸 Taking a photo with {self.camera_megapixels}MP camera")

    def install_app(self, app_name):
        print(f"📲 Installing {app_name} on {self.brand} {self.model}")

# Create objects
phone1 = Smartphone("Samsung", "Galaxy S25", "256GB", 108)
phone2 = Smartphone("Apple", "iPhone 16", "512GB", 64)

# Test methods
print(phone1.info())
phone1.take_photo()
phone2.install_app("WhatsApp")
