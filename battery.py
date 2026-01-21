from datetime import datetime
import json


class Battery:
    """Battery class representing a device battery with comprehensive features"""
    
    DRAIN_RATES = {
        "normal": 5,
        "heavy": 10,
        "power_saving": 2,
        "gaming": 15,
        "idle": 1
    }
    
    def __init__(self, device_name="Device", initial_level=100):
        """Initialize battery with validation"""
        if not isinstance(device_name, str) or not device_name.strip():
            raise ValueError("Device name must be a non-empty string")
        
        if not isinstance(initial_level, (int, float)):
            raise TypeError("Battery level must be a number")
        
        if not 0 <= initial_level <= 100:
            raise ValueError("Battery level must be between 0 and 100")
        
        self._device_name = device_name.strip()
        self._level = float(initial_level)
        self._usage_type = "normal"
        self._is_charging = False
        self._charger = None
        self._power_saving_mode = False
        self._max_capacity = 100.0
        self._health = 100.0
        self._charge_cycles = 0
        self._created_at = datetime.now()
    
    # Getters and Setters (Encapsulation)
    @property
    def device_name(self):
        return self._device_name
    
    @property
    def level(self):
        return round(self._level, 2)
    
    @level.setter
    def level(self, value):
        if not 0 <= value <= 100:
            raise ValueError("Battery level must be between 0 and 100")
        self._level = value
    
    @property
    def usage_type(self):
        return self._usage_type
    
    @usage_type.setter
    def usage_type(self, value):
        if value not in self.DRAIN_RATES:
            raise ValueError(f"Invalid usage type. Choose from {list(self.DRAIN_RATES.keys())}")
        self._usage_type = value
    
    @property
    def is_charging(self):
        return self._is_charging
    
    @property
    def power_saving_mode(self):
        return self._power_saving_mode
    
    @property
    def health(self):
        return round(self._health, 2)
    
    @property
    def charge_cycles(self):
        return self._charge_cycles
    
    def drain(self, minutes=1):
        """Drain battery based on usage type"""
        try:
            if self._is_charging:
                return self._level
            
            if minutes <= 0:
                raise ValueError("Minutes must be positive")
            
            usage_mode = "power_saving" if self._power_saving_mode else self._usage_type
            drain_rate = self.DRAIN_RATES.get(usage_mode, 5)
            drain_amount = (drain_rate / 60) * minutes
            
            self._level = max(0, self._level - drain_amount)
            
            # Auto-enable power saving at 20%
            if self._level <= 20 and not self._power_saving_mode:
                self._power_saving_mode = True
            
            return self._level
            
        except Exception as e:
            raise RuntimeError(f"Error during battery drain: {str(e)}")
    
    def charge(self, charger, hours=1):
        """Charge battery using a charger object"""
        try:
            if not hasattr(charger, 'get_charge_rate'):
                raise TypeError("Invalid charger object")
            
            if hours <= 0:
                raise ValueError("Charging hours must be positive")
            
            self._charger = charger
            self._is_charging = True
            
            charge_rate = charger.get_charge_rate()
            effective_rate = charge_rate * (self._health / 100)
            charge_amount = effective_rate * hours
            
            old_level = self._level
            self._level = min(100, self._level + charge_amount)
            
            # Track charge cycles
            if old_level < 100 and self._level >= 100:
                self._charge_cycles += 1
                self._update_health()
            
            # Disable power saving when charged above 25%
            if self._level > 25:
                self._power_saving_mode = False
            
            return self._level
            
        except Exception as e:
            raise RuntimeError(f"Error during charging: {str(e)}")
    
    def _update_health(self):
        """Update battery health based on charge cycles"""
        # Battery degrades by 0.05% per charge cycle
        degradation = self._charge_cycles * 0.05
        self._health = max(70, 100 - degradation)
    
    def disconnect_charger(self):
        """Disconnect charger from battery"""
        self._charger = None
        self._is_charging = False
    
    def enable_power_saving(self):
        """Manually enable power saving mode"""
        self._power_saving_mode = True
    
    def disable_power_saving(self):
        """Manually disable power saving mode"""
        if self._level > 20:
            self._power_saving_mode = False
        else:
            raise ValueError("Cannot disable power saving below 20% battery")
    
    def get_info(self):
        """Get complete battery information"""
        return {
            "device_name": self._device_name,
            "level": self.level,
            "usage_type": self._usage_type,
            "is_charging": self._is_charging,
            "power_saving_mode": self._power_saving_mode,
            "health": self.health,
            "charge_cycles": self._charge_cycles,
            "max_capacity": self._max_capacity
        }
    
    def __str__(self):
        """String representation of battery"""
        return f"Battery({self._device_name}: {self.level}%, Health: {self.health}%)"
    
    def __repr__(self):
        """Developer-friendly representation"""
        return f"Battery(device='{self._device_name}', level={self.level}, health={self.health})"