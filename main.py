class Vehicle:
    def __init__(self, name, capacity, base_fare):
        """
        Vehicle class constructor
        
        Args:
            name (str): Name of the vehicle
            capacity (int): Maximum passenger capacity
            base_fare (float): Base fare per passenger
        """
        self.name = name
        self.capacity = capacity
        self.base_fare = base_fare
        self.passengers = 0
    
    def set_passengers(self, num_passengers):
        """
        Set the number of passengers
        
        Args:
            num_passengers (int): Number of passengers boarding
            
        Returns:
            bool: True if successful, False if exceeds capacity
        """
        if 0 <= num_passengers <= self.capacity:
            self.passengers = num_passengers
            return True
        else:
            print(f"Error: Cannot accommodate {num_passengers} passengers. Capacity: {self.capacity}")
            return False
    
    def calculate_fare(self):
        """
        Calculate basic fare (to be overridden by child classes)
        
        Returns:
            float: Total fare
        """
        return self.passengers * self.base_fare
    
    def display_info(self):
        """Display vehicle information"""
        print(f"Vehicle: {self.name}")
        print(f"Capacity: {self.capacity}")
        print(f"Current Passengers: {self.passengers}")
        print(f"Base Fare per Passenger: ${self.base_fare:.2f}")


class Bus(Vehicle):
    def __init__(self, name, capacity, base_fare, bus_type="standard"):
        """
        Bus class inheriting from Vehicle
        
        Args:
            name (str): Name of the bus
            capacity (int): Maximum passenger capacity
            base_fare (float): Base fare per passenger
            bus_type (str): Type of bus (standard, luxury, express)
        """
        super().__init__(name, capacity, base_fare)
        self.bus_type = bus_type
        self.maintenance_fee = 50  # Fixed maintenance fee
        self.fuel_surcharge = 0
    
    def set_fuel_surcharge(self, surcharge_percentage):
        """
        Set fuel surcharge percentage
        
        Args:
            surcharge_percentage (float): Fuel surcharge as percentage (e.g., 10 for 10%)
        """
        self.fuel_surcharge = surcharge_percentage / 100
    
    def calculate_fare(self):
        """
        Calculate total fare including maintenance fee and fuel surcharge
        
        Returns:
            float: Total fare
        """
        # Calculate base fare from parent class
        base_total = super().calculate_fare()
        
        # Apply bus type multiplier
        type_multiplier = self._get_type_multiplier()
        
        # Calculate fare with type multiplier
        fare_with_type = base_total * type_multiplier
        
        # Add fuel surcharge
        fare_with_fuel = fare_with_type * (1 + self.fuel_surcharge)
        
        # Add maintenance fee
        total_fare = fare_with_fuel + self.maintenance_fee
        
        return total_fare
    
    def _get_type_multiplier(self):
        """Get fare multiplier based on bus type"""
        multipliers = {
            "standard": 1.0,
            "express": 1.2,
            "luxury": 1.5,
            "ac": 1.3
        }
        return multipliers.get(self.bus_type.lower(), 1.0)
    
    def display_info(self):
        """Display bus information with fare details"""
        super().display_info()
        print(f"Bus Type: {self.bus_type.title()}")
        print(f"Maintenance Fee: ${self.maintenance_fee:.2f}")
        print(f"Fuel Surcharge: {self.fuel_surcharge * 100:.1f}%")
        print(f"Type Multiplier: {self._get_type_multiplier():.1f}")
        
        # Calculate and display fare breakdown
        base_total = self.passengers * self.base_fare
        type_multiplier = self._get_type_multiplier()
        fare_with_type = base_total * type_multiplier
        fuel_charge = fare_with_type * self.fuel_surcharge
        
        print("\nFare Breakdown:")
        print(f"Base Fare: ${base_total:.2f}")
        print(f"After Type Multiplier: ${fare_with_type:.2f}")
        print(f"Fuel Surcharge: ${fuel_charge:.2f}")
        print(f"Maintenance Fee: ${self.maintenance_fee:.2f}")
        print(f"TOTAL FARE: ${self.calculate_fare():.2f}")


# Advanced Bus Class with Additional Features
class AdvancedBus(Bus):
    def __init__(self, name, capacity, base_fare, bus_type="standard", has_wifi=False, has_charging=False):
        """
        Advanced Bus with additional amenities
        
        Args:
            has_wifi (bool): Whether bus has WiFi
            has_charging (bool): Whether bus has charging ports
        """
        super().__init__(name, capacity, base_fare, bus_type)
        self.has_wifi = has_wifi
        self.has_charging = has_charging
        self.amenity_fee = 0
    
    def calculate_amenity_fee(self):
        """Calculate additional fees for amenities"""
        amenity_fee = 0
        if self.has_wifi:
            amenity_fee += 2 * self.passengers  # $2 per passenger for WiFi
        if self.has_charging:
            amenity_fee += 1 * self.passengers  # $1 per passenger for charging
        return amenity_fee
    
    def calculate_fare(self):
        """Calculate total fare including amenity fees"""
        base_fare = super().calculate_fare()
        amenity_fee = self.calculate_amenity_fee()
        return base_fare + amenity_fee
    
    def display_info(self):
        """Display advanced bus information"""
        super().display_info()
        print(f"Amenities - WiFi: {self.has_wifi}, Charging: {self.has_charging}")
        print(f"Amenity Fee: ${self.calculate_amenity_fee():.2f}")
        print(f"FINAL TOTAL: ${self.calculate_fare():.2f}")


# Demonstration and Testing
def demonstrate_bus_fare_calculation():
    """Demonstrate the bus fare calculation system"""
    
    print("=== BUS FARE CALCULATION SYSTEM ===\n")
    
    # Test Case 1: Standard Bus
    print("1. STANDARD BUS")
    bus1 = Bus("City Transit", 50, 2.50, "standard")
    bus1.set_passengers(30)
    bus1.set_fuel_surcharge(5)  # 5% fuel surcharge
    bus1.display_info()
    
    print("\n" + "="*50 + "\n")
    
    # Test Case 2: Luxury Bus
    print("2. LUXURY BUS")
    bus2 = Bus("Premium Travel", 40, 5.00, "luxury")
    bus2.set_passengers(25)
    bus2.set_fuel_surcharge(8)  # 8% fuel surcharge
    bus2.display_info()
    
    print("\n" + "="*50 + "\n")
    
    # Test Case 3: Express AC Bus
    print("3. EXPRESS AC BUS")
    bus3 = Bus("Express Line", 45, 4.00, "express")
    bus3.set_passengers(40)
    bus3.set_fuel_surcharge(6)  # 6% fuel surcharge
    bus3.display_info()
    
    print("\n" + "="*50 + "\n")
    
    # Test Case 4: Advanced Bus with Amenities
    print("4. ADVANCED BUS WITH AMENITIES")
    advanced_bus = AdvancedBus("Tech Bus", 35, 6.00, "luxury", has_wifi=True, has_charging=True)
    advanced_bus.set_passengers(20)
    advanced_bus.set_fuel_surcharge(7)
    advanced_bus.display_info()
    
    print("\n" + "="*50 + "\n")
    
    # Test Case 5: Capacity Validation
    print("5. CAPACITY VALIDATION TEST")
    test_bus = Bus("Test Bus", 10, 3.00)
    test_bus.set_passengers(15)  # Should show error
    test_bus.set_passengers(8)   # Should work
    test_bus.display_info()


# Additional utility functions
def compare_bus_fares():
    """Compare fares for different bus types with same parameters"""
    print("\n=== FARE COMPARISON ===")
    
    passengers = 25
    base_fare = 3.00
    fuel_surcharge = 5
    
    bus_types = ["standard", "express", "luxury", "ac"]
    
    for bus_type in bus_types:
        bus = Bus(f"{bus_type.title()} Bus", 50, base_fare, bus_type)
        bus.set_passengers(passengers)
        bus.set_fuel_surcharge(fuel_surcharge)
        total_fare = bus.calculate_fare()
        print(f"{bus_type.title():<10}: ${total_fare:.2f}")


# Run the demonstration
if __name__ == "__main__":
    demonstrate_bus_fare_calculation()
    compare_bus_fares()