# Eufy Robot Vacuum Skill for OpenClaw

[![Buy Me a Coffee](https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png)](https://buymeacoffee.com/goofoo)

Control Eufy RoboVac robot vacuums through OpenClaw.

## Installation

```bash
openclaw skills install eufy-robot
```

## Requirements

```bash
pip install eufy-robovac
```

## Configuration

Add to your OpenClaw config:

```json
{
  "skills": {
    "eufy-robot": {
      "email": "your-eufy-app-email",
      "password": "your-eufy-app-password",
      "device_id": "your-vacuum-device-id"
    }
  }
}
```

Or use environment variables:
```bash
export EUFY_EMAIL="your-email@example.com"
export EUFY_PASSWORD="your-password"
export EUFY_DEVICE_ID="your-device-id"
```

## Usage

```
Start the robot vacuum
Stop the vacuum
Pause cleaning
Send vacuum home
Check vacuum status
What's the battery level?
Where is the vacuum?
```

## Features

- Start/stop cleaning
- Pause/resume
- Return to dock
- Get status (battery, cleaning state, position)
- Find my vacuum (play sound)
- Set cleaning mode (auto, spot, edge, etc.)
- Adjust suction power

## Finding Your Device ID

Run the discovery script:
```bash
cd ~/.openclaw/skills/eufy-robot
python3 discover_devices.py
```

## Supported Models

Most Eufy RoboVac models including:
- RoboVac 11S
- RoboVac 30C
- RoboVac G30
- RoboVac X8
- And other WiFi-enabled models

## Security Note

Your Eufy credentials are stored locally. The skill connects directly to Eufy's servers - no third-party services involved.
