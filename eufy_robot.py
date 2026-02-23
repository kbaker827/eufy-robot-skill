#!/usr/bin/env python3
"""
Eufy Robot Vacuum Skill for OpenClaw
Control Eufy RoboVac devices
"""

import os
import sys
from typing import Optional, Dict, Any

try:
    from robovac import Robovac
    EUFY_AVAILABLE = True
except ImportError:
    EUFY_AVAILABLE = False
    print("⚠️  eufy-robovac not installed. Run: pip install eufy-robovac")


class EufyRobotSkill:
    """Eufy RoboVac control skill"""
    
    def __init__(self, email: Optional[str] = None, password: Optional[str] = None, device_id: Optional[str] = None):
        self.email = email or os.getenv('EUFY_EMAIL')
        self.password = password or os.getenv('EUFY_PASSWORD')
        self.device_id = device_id or os.getenv('EUFY_DEVICE_ID')
        self.vacuum = None
        
        if not EUFY_AVAILABLE:
            raise ImportError("eufy-robovac library not installed. Run: pip install eufy-robovac")
        
        if self.email and self.password:
            self._connect()
    
    def _connect(self):
        """Connect to Eufy vacuum"""
        try:
            if self.device_id:
                self.vacuum = Robovac(self.device_id, self.email, self.password)
            else:
                # Auto-discover first device
                devices = Robovac.discover(self.email, self.password)
                if devices:
                    self.vacuum = devices[0]
                    self.device_id = self.vacuum.device_id
                else:
                    raise Exception("No Eufy vacuums found on account")
        except Exception as e:
            raise Exception(f"Failed to connect to Eufy vacuum: {str(e)}")
    
    def start_cleaning(self) -> str:
        """Start the vacuum cleaning"""
        try:
            if not self.vacuum:
                self._connect()
            self.vacuum.start_cleaning()
            return "🧹 Robot vacuum started cleaning"
        except Exception as e:
            return f"❌ Failed to start vacuum: {str(e)}"
    
    def stop_cleaning(self) -> str:
        """Stop the vacuum"""
        try:
            if not self.vacuum:
                self._connect()
            self.vacuum.stop_cleaning()
            return "🛑 Robot vacuum stopped"
        except Exception as e:
            return f"❌ Failed to stop vacuum: {str(e)}"
    
    def pause_cleaning(self) -> str:
        """Pause the vacuum"""
        try:
            if not self.vacuum:
                self._connect()
            self.vacuum.pause_cleaning()
            return "⏸️ Robot vacuum paused"
        except Exception as e:
            return f"❌ Failed to pause vacuum: {str(e)}"
    
    def return_to_dock(self) -> str:
        """Send vacuum back to charging dock"""
        try:
            if not self.vacuum:
                self._connect()
            self.vacuum.go_home()
            return "🔌 Robot vacuum returning to dock"
        except Exception as e:
            return f"❌ Failed to send vacuum home: {str(e)}"
    
    def get_status(self) -> str:
        """Get current vacuum status"""
        try:
            if not self.vacuum:
                self._connect()
            
            status = self.vacuum.get_status()
            
            # Parse status
            battery = status.get('battery', 'Unknown')
            state = status.get('state', 'Unknown')
            mode = status.get('cleaning_mode', 'Unknown')
            error = status.get('error', None)
            
            # Format state
            state_emoji = {
                'cleaning': '🧹 Cleaning',
                'paused': '⏸️ Paused',
                'returning': '🔌 Returning to dock',
                'charging': '🔋 Charging',
                'standby': '💤 Standby',
                'error': '❌ Error'
            }.get(state, state)
            
            result = [
                "🤖 Eufy RoboVac Status:",
                "",
                f"📊 State: {state_emoji}",
                f"🔋 Battery: {battery}%",
            ]
            
            if mode != 'Unknown':
                result.append(f"🧹 Mode: {mode}")
            
            if error:
                result.append(f"❌ Error: {error}")
            
            return "\n".join(result)
            
        except Exception as e:
            return f"❌ Failed to get status: {str(e)}"
    
    def find_vacuum(self) -> str:
        """Play sound to locate vacuum"""
        try:
            if not self.vacuum:
                self._connect()
            self.vacuum.find_me()
            return "🔊 Playing sound to help you find the vacuum"
        except Exception as e:
            return f"❌ Failed to find vacuum: {str(e)}"
    
    def set_mode(self, mode: str) -> str:
        """Set cleaning mode (auto, spot, edge, etc.)"""
        try:
            if not self.vacuum:
                self._connect()
            
            valid_modes = ['auto', 'spot', 'edge', 'single_room', 'manual']
            mode = mode.lower()
            
            if mode not in valid_modes:
                return f"❌ Invalid mode '{mode}'. Valid modes: {', '.join(valid_modes)}"
            
            self.vacuum.set_cleaning_mode(mode)
            return f"🧹 Cleaning mode set to {mode}"
            
        except Exception as e:
            return f"❌ Failed to set mode: {str(e)}"
    
    def set_suction_power(self, power: str) -> str:
        """Set suction power (low, medium, high, max)"""
        try:
            if not self.vacuum:
                self._connect()
            
            valid_powers = ['low', 'medium', 'high', 'max']
            power = power.lower()
            
            if power not in valid_powers:
                return f"❌ Invalid power '{power}'. Valid: {', '.join(valid_powers)}"
            
            self.vacuum.set_suction_power(power)
            return f"💨 Suction power set to {power}"
            
        except Exception as e:
            return f"❌ Failed to set suction power: {str(e)}"


# Tool functions for OpenClaw integration
def start_vacuum() -> str:
    """Start the robot vacuum cleaning"""
    skill = EufyRobotSkill()
    return skill.start_cleaning()

def stop_vacuum() -> str:
    """Stop the robot vacuum"""
    skill = EufyRobotSkill()
    return skill.stop_cleaning()

def pause_vacuum() -> str:
    """Pause the robot vacuum"""
    skill = EufyRobotSkill()
    return skill.pause_cleaning()

def dock_vacuum() -> str:
    """Send robot vacuum back to charging dock"""
    skill = EufyRobotSkill()
    return skill.return_to_dock()

def get_vacuum_status() -> str:
    """Get robot vacuum status (battery, state, etc.)"""
    skill = EufyRobotSkill()
    return skill.get_status()

def find_vacuum() -> str:
    """Play sound to locate the vacuum"""
    skill = EufyRobotSkill()
    return skill.find_vacuum()

def set_cleaning_mode(mode: str) -> str:
    """Set cleaning mode (auto, spot, edge, etc.)"""
    skill = EufyRobotSkill()
    return skill.set_mode(mode)

def set_suction(power: str) -> str:
    """Set suction power (low, medium, high, max)"""
    skill = EufyRobotSkill()
    return skill.set_suction_power(power)


# Device discovery utility
def discover_devices(email: Optional[str] = None, password: Optional[str] = None) -> str:
    """Discover Eufy devices on account"""
    try:
        if not EUFY_AVAILABLE:
            return "❌ eufy-robovac library not installed. Run: pip install eufy-robovac"
        
        email = email or os.getenv('EUFY_EMAIL')
        password = password or os.getenv('EUFY_PASSWORD')
        
        if not email or not password:
            return "❌ Email and password required"
        
        devices = Robovac.discover(email, password)
        
        if not devices:
            return "No Eufy devices found on this account"
        
        result = ["🤖 Found Eufy Devices:", ""]
        for device in devices:
            result.append(f"• {device.name}")
            result.append(f"  Device ID: {device.device_id}")
            result.append(f"  Model: {device.model}")
            result.append("")
        
        return "\n".join(result)
        
    except Exception as e:
        return f"❌ Discovery failed: {str(e)}"


# For testing directly
if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python eufy_robot.py [start|stop|pause|dock|status|find|discover]")
        print("       python eufy_robot.py mode [auto|spot|edge|single_room]")
        print("       python eufy_robot.py suction [low|medium|high|max]")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "discover":
        print(discover_devices())
    elif command == "start":
        print(start_vacuum())
    elif command == "stop":
        print(stop_vacuum())
    elif command == "pause":
        print(pause_vacuum())
    elif command == "dock":
        print(dock_vacuum())
    elif command == "status":
        print(get_vacuum_status())
    elif command == "find":
        print(find_vacuum())
    elif command == "mode" and len(sys.argv) > 2:
        print(set_cleaning_mode(sys.argv[2]))
    elif command == "suction" and len(sys.argv) > 2:
        print(set_suction(sys.argv[2]))
    else:
        print(f"Unknown command: {command}")
