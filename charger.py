from abc import ABC, abstractmethod


class Charger(ABC):
    """Abstract base class for all charger types"""
    
    def __init__(self, name):
        self._name = name
    
    @abstractmethod
    def get_charge_rate(self):
        """Return the charging rate per hour"""
        pass
    
    @abstractmethod
    def get_charger_type(self):
        """Return the type of charger"""
        pass
    
    def get_name(self):
        return self._name
    
    def __str__(self):
        return f"{self.get_charger_type()} ({self.get_charge_rate()}%/hour)"


class FastCharger(Charger):
    """Fast charger - 15% per hour"""
    
    def __init__(self):
        super().__init__("Fast Charger")
    
    def get_charge_rate(self):
        return 15
    
    def get_charger_type(self):
        return "Fast Charger"


class NormalCharger(Charger):
    """Normal charger - 8% per hour"""
    
    def __init__(self):
        super().__init__("Normal Charger")
    
    def get_charge_rate(self):
        return 8
    
    def get_charger_type(self):
        return "Normal Charger"


class WirelessCharger(Charger):
    """Wireless charger - 5% per hour"""
    
    def __init__(self):
        super().__init__("Wireless Charger")
    
    def get_charge_rate(self):
        return 5
    
    def get_charger_type(self):
        return "Wireless Charger"


class SuperFastCharger(Charger):
    """Super fast charger - 25% per hour"""
    
    def __init__(self):
        super().__init__("Super Fast Charger")
    
    def get_charge_rate(self):
        return 25
    
    def get_charger_type(self):
        return "Super Fast Charger"


def get_charger_by_type(charger_type):
    """Factory method to create charger objects"""
    chargers = {
        "fast": FastCharger,
        "normal": NormalCharger,
        "wireless": WirelessCharger,
        "superfast": SuperFastCharger
    }
    
    charger_class = chargers.get(charger_type.lower())
    if not charger_class:
        raise ValueError(f"Invalid charger type: {charger_type}")
    
    return charger_class()