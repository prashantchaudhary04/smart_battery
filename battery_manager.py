import json
import os
from datetime import datetime


class BatteryManager:
    """Manages multiple battery devices with persistence"""
    
    def __init__(self, data_file="battery_data.json"):
        self.data_file = data_file
        self.batteries = {}
        self.logger = None  # Will be set externally
    
    def add_battery(self, battery):
        """Add a battery to the manager"""
        try:
            if not hasattr(battery, 'device_name'):
                raise TypeError("Invalid battery object")
            
            if battery.device_name in self.batteries:
                raise ValueError(f"Device '{battery.device_name}' already exists")
            
            self.batteries[battery.device_name] = battery
            
            if self.logger:
                self.logger.log_event(
                    "DEVICE_ADDED",
                    battery.device_name,
                    battery.level,
                    f"Device '{battery.device_name}' added to system"
                )
            
            return True
        except Exception as e:
            print(f"Error adding battery: {str(e)}")
            return False
    
    def remove_battery(self, device_name):
        """Remove a battery from the manager"""
        try:
            if device_name not in self.batteries:
                raise ValueError(f"Device '{device_name}' not found")
            
            battery = self.batteries[device_name]
            
            if self.logger:
                self.logger.log_event(
                    "DEVICE_REMOVED",
                    device_name,
                    battery.level,
                    f"Device '{device_name}' removed from system"
                )
            
            del self.batteries[device_name]
            return True
        except Exception as e:
            print(f"Error removing battery: {str(e)}")
            return False
    
    def get_battery(self, device_name):
        """Get battery by device name"""
        return self.batteries.get(device_name)
    
    def get_all_batteries(self):
        """Get all batteries"""
        return self.batteries
    
    def save_to_file(self):
        """Save all battery data to file"""
        try:
            data = {
                "saved_at": datetime.now().isoformat(),
                "total_devices": len(self.batteries),
                "batteries": {}
            }
            
            for device_name, battery in self.batteries.items():
                data["batteries"][device_name] = battery.get_info()
            
            # Create backup of existing file
            if os.path.exists(self.data_file):
                backup_file = self.data_file + ".backup"
                with open(self.data_file, 'r') as f_in:
                    with open(backup_file, 'w') as f_out:
                        f_out.write(f_in.read())
            
            # Save new data
            with open(self.data_file, 'w') as f:
                json.dump(data, f, indent=2)
            
            return True
        except IOError as e:
            print(f"Error saving data: {str(e)}")
            return False
        except Exception as e:
            print(f"Unexpected error during save: {str(e)}")
            return False
    
    def load_from_file(self):
        """Load battery data from file"""
        try:
            if not os.path.exists(self.data_file):
                return False
            
            with open(self.data_file, 'r') as f:
                data = json.load(f)
            
            # Import Battery class here to avoid circular imports
            from battery import Battery
            
            loaded_count = 0
            for device_name, battery_data in data.get("batteries", {}).items():
                try:
                    battery = Battery(
                        device_name=battery_data["device_name"],
                        initial_level=battery_data["level"]
                    )
                    
                    # Restore battery state
                    battery._usage_type = battery_data.get("usage_type", "normal")
                    battery._is_charging = battery_data.get("is_charging", False)
                    battery._power_saving_mode = battery_data.get("power_saving_mode", False)
                    battery._health = battery_data.get("health", 100)
                    battery._charge_cycles = battery_data.get("charge_cycles", 0)
                    
                    self.batteries[device_name] = battery
                    loaded_count += 1
                except Exception as e:
                    print(f"Error loading battery '{device_name}': {str(e)}")
            
            return loaded_count > 0
        except FileNotFoundError:
            return False
        except json.JSONDecodeError as e:
            print(f"Error reading data file: {str(e)}")
            return False
        except Exception as e:
            print(f"Unexpected error during load: {str(e)}")
            return False
    
    def get_statistics(self):
        """Get overall statistics for all batteries"""
        try:
            if not self.batteries:
                return None
            
            total_batteries = len(self.batteries)
            avg_level = sum(b.level for b in self.batteries.values()) / total_batteries
            avg_health = sum(b.health for b in self.batteries.values()) / total_batteries
            total_cycles = sum(b.charge_cycles for b in self.batteries.values())
            
            low_batteries = [name for name, b in self.batteries.items() if b.level <= 20]
            charging_batteries = [name for name, b in self.batteries.items() if b.is_charging]
            
            return {
                "total_devices": total_batteries,
                "average_battery_level": round(avg_level, 2),
                "average_health": round(avg_health, 2),
                "total_charge_cycles": total_cycles,
                "low_battery_devices": low_batteries,
                "charging_devices": charging_batteries
            }
        except Exception as e:
            print(f"Error calculating statistics: {str(e)}")
            return None