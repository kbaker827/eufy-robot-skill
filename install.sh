#!/bin/bash
# Install Eufy Robot Skill for OpenClaw

echo "🤖 Installing Eufy Robot Vacuum Skill..."
echo ""

SKILL_DIR="$(cd "$(dirname "$0")" && pwd)"

cd "$SKILL_DIR"

# Install Python dependencies
echo "Installing Python dependencies..."
pip3 install -r requirements.txt

echo ""
echo "✅ Dependencies installed"
echo ""
echo "Next steps:"
echo ""
echo "1. Copy skill to OpenClaw:"
echo "   cp -r $SKILL_DIR ~/.openclaw/skills/eufy-robot"
echo ""
echo "2. Discover your devices:"
echo "   export EUFY_EMAIL='your-email@example.com'"
echo "   export EUFY_PASSWORD='your-password'"
echo "   python3 ~/.openclaw/skills/eufy-robot/discover_devices.py"
echo ""
echo "3. Configure OpenClaw (~/.openclaw/openclaw.json):"
echo '   {'
echo '     "skills": {'
echo '       "eufy-robot": {'
echo '         "email": "your-email",'
echo '         "password": "your-password",'
echo '         "device_id": "your-device-id"'
echo '       }'
echo '     }'
echo '   }'
echo ""
echo "4. Restart OpenClaw:"
echo "   openclaw gateway restart"
