import json
from datetime import datetime
import os


class BatteryEvent:
    """Represents a single battery event"""
    
    def __init__(self, event_type, device_name, battery_level, message, details=None):
        self.timestamp = datetime.now()
        self.event_type = event_type
        self.device_name = device_name
        self.battery_level = battery_level
        self.message = message
        self.details = details or {}
    
    def to_dict(self):
        """Convert event to dictionary"""
        return {
            "timestamp": self.timestamp.isoformat(),
            "event_type": self.event_type,
            "device_name": self.device_name,
            "battery_level": self.battery_level,
            "message": self.message,
            "details": self.details
        }
    
    def __str__(self):
        return f"[{self.timestamp.strftime('%Y-%m-%d %H:%M:%S')}] {self.event_type}: {self.message}"


class EventLogger:
    """Handles logging of battery events with file persistence"""
    
    def __init__(self, log_file="battery_events.json"):
        self.log_file = log_file
        self.events = []
        self._load_events()
    
    def log_event(self, event_type, device_name, battery_level, message, details=None):
        """Log a new battery event"""
        try:
            event = BatteryEvent(event_type, device_name, battery_level, message, details)
            self.events.append(event)
            
            # Auto-save to file
            self._save_events()
            
            return event
        except Exception as e:
            print(f"Error logging event: {str(e)}")
            return None
    
    def _save_events(self):
        """Save events to JSON file"""
        try:
            # Keep only last 500 events to prevent file bloat
            events_to_save = self.events[-500:]
            
            data = {
                "last_updated": datetime.now().isoformat(),
                "total_events": len(events_to_save),
                "events": [event.to_dict() for event in events_to_save]
            }
            
            with open(self.log_file, 'w') as f:
                json.dump(data, f, indent=2)
                
        except IOError as e:
            print(f"Error saving events to file: {str(e)}")
        except Exception as e:
            print(f"Unexpected error saving events: {str(e)}")
    
    def _load_events(self):
        """Load events from JSON file"""
        try:
            if not os.path.exists(self.log_file):
                return
            
            with open(self.log_file, 'r') as f:
                data = json.load(f)
            
            self.events = []
            for event_data in data.get("events", []):
                # Reconstruct event objects
                event = BatteryEvent(
                    event_data["event_type"],
                    event_data["device_name"],
                    event_data["battery_level"],
                    event_data["message"],
                    event_data.get("details", {})
                )
                event.timestamp = datetime.fromisoformat(event_data["timestamp"])
                self.events.append(event)
                
        except FileNotFoundError:
            pass  # File doesn't exist yet
        except json.JSONDecodeError as e:
            print(f"Error reading log file: {str(e)}")
        except Exception as e:
            print(f"Unexpected error loading events: {str(e)}")
    
    def get_events_by_device(self, device_name):
        """Get all events for a specific device"""
        return [event for event in self.events if event.device_name == device_name]
    
    def get_recent_events(self, count=10):
        """Get most recent events"""
        return self.events[-count:]
    
    def export_to_text(self, filename="battery_logs.txt", device_name=None):
        """Export events to a text file"""
        try:
            events_to_export = self.events
            if device_name:
                events_to_export = self.get_events_by_device(device_name)
            
            with open(filename, 'w') as f:
                f.write("=" * 80 + "\n")
                f.write("BATTERY EVENT LOGS\n")
                if device_name:
                    f.write(f"Device: {device_name}\n")
                f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"Total Events: {len(events_to_export)}\n")
                f.write("=" * 80 + "\n\n")
                
                for event in events_to_export:
                    f.write(str(event) + "\n")
                    f.write(f"  Battery Level: {event.battery_level}%\n")
                    if event.details:
                        f.write(f"  Details: {event.details}\n")
                    f.write("-" * 80 + "\n")
            
            return True
        except IOError as e:
            print(f"Error exporting logs: {str(e)}")
            return False