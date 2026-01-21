class BatteryAlert:
    """Handles battery alerts and warnings"""
    
    ALERT_LEVELS = {
        "CRITICAL": {"threshold": 10, "emoji": "🚨", "priority": 1},
        "WARNING": {"threshold": 20, "emoji": "⚠️", "priority": 2},
        "LOW": {"threshold": 30, "emoji": "🔋", "priority": 3},
        "FULL": {"threshold": 100, "emoji": "✅", "priority": 4},
        "INFO": {"threshold": None, "emoji": "ℹ️", "priority": 5}
    }
    
    @staticmethod
    def get_alert(battery_level, is_charging=False):
        """Get appropriate alert message based on battery level"""
        try:
            if not isinstance(battery_level, (int, float)):
                raise TypeError("Battery level must be a number")
            
            if battery_level <= 0:
                return {
                    "level": "CRITICAL",
                    "message": "🚨 CRITICAL: Battery depleted! Device will shut down.",
                    "priority": 0
                }
            
            if battery_level <= 10:
                return {
                    "level": "CRITICAL",
                    "message": "🚨 CRITICAL: Battery critically low! Charge immediately.",
                    "priority": 1
                }
            
            if battery_level <= 20:
                return {
                    "level": "WARNING",
                    "message": "⚠️ WARNING: Battery low! Please charge your device.",
                    "priority": 2
                }
            
            if battery_level <= 30:
                return {
                    "level": "LOW",
                    "message": "🔋 Battery getting low. Consider charging soon.",
                    "priority": 3
                }
            
            if battery_level >= 100 and is_charging:
                return {
                    "level": "FULL",
                    "message": "✅ Battery fully charged! Please unplug the charger.",
                    "priority": 4
                }
            
            return None
            
        except Exception as e:
            return {
                "level": "ERROR",
                "message": f"Error generating alert: {str(e)}",
                "priority": 0
            }
    
    @staticmethod
    def get_health_alert(health_percentage):
        """Get alert for battery health"""
        try:
            if health_percentage < 70:
                return "⚠️ Battery health is degraded. Consider battery replacement."
            elif health_percentage < 85:
                return "ℹ️ Battery health is good but showing signs of wear."
            else:
                return "✅ Battery health is excellent."
        except Exception as e:
            return f"Error checking health: {str(e)}"