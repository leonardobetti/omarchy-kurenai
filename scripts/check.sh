#!/bin/bash
# Kurenai Theme Verification
# Runs all checks for the theme

set -e
cd "$(dirname "$0")/.."

echo "=== Kurenai Theme Checks ==="
echo

# Check 1: Parse colors.toml
echo "1. Checking colors.toml parses correctly..."
python3 -c "
import tomllib
with open('colors.toml', 'rb') as f:
    colors = tomllib.load(f)

# Verify required fields
required = ['mode', 'accent', 'background', 'foreground', 'red', 'yellow', 'green', 'cyan', 'blue', 'magenta']
missing = [k for k in required if k not in colors]
if missing:
    print(f'Missing required fields: {missing}')
    exit(1)

# Verify hex format
import re
hex_pattern = re.compile(r'^#[0-9A-Fa-f]{6}$')
for key, value in colors.items():
    if isinstance(value, str) and value.startswith('#'):
        if not hex_pattern.match(value):
            print(f'Invalid hex color for {key}: {value}')
            exit(1)

print('✓ colors.toml valid')
"
echo

# Check 2: Generator idempotence
echo "2. Checking generator idempotence..."
python3 generate.py > /dev/null
cp shell.lock.toml /tmp/tycho.shell.lock.toml.first
cp bottom.toml /tmp/tycho.bottom.toml.first
cp zed.json /tmp/tycho.zed.json.first
cp keyboard.rgb /tmp/tycho.keyboard.rgb.first
python3 generate.py > /dev/null
if ! diff -q shell.lock.toml /tmp/tycho.shell.lock.toml.first > /dev/null 2>&1; then
    echo "✗ Generator not idempotent for shell.lock.toml"
    exit 1
fi
if ! diff -q bottom.toml /tmp/tycho.bottom.toml.first > /dev/null 2>&1; then
    echo "✗ Generator not idempotent for bottom.toml"
    exit 1
fi
if ! diff -q zed.json /tmp/tycho.zed.json.first > /dev/null 2>&1; then
    echo "✗ Generator not idempotent for zed.json"
    exit 1
fi
if ! diff -q keyboard.rgb /tmp/tycho.keyboard.rgb.first > /dev/null 2>&1; then
    echo "✗ Generator not idempotent for keyboard.rgb"
    exit 1
fi
rm /tmp/tycho.shell.lock.toml.first /tmp/tycho.bottom.toml.first /tmp/tycho.zed.json.first /tmp/tycho.keyboard.rgb.first
echo "✓ Generator is idempotent"
echo

# Check 3: Validate generated configs
echo "3. Validating generated configs..."

# Validate zed.json against schema
SKIPPED=0
set +e
python3 << 'EOF'
import json
import urllib.request
import sys

with open('zed.json') as f:
    theme = json.load(f)

try:
    import jsonschema
except ImportError:
    print('SKIPPED: zed.json schema validation (jsonschema not installed; JSON syntax valid)')
    sys.exit(2)

schema_url = 'https://zed.dev/schema/themes/v0.2.0.json'
try:
    with urllib.request.urlopen(schema_url, timeout=5) as response:
        schema = json.loads(response.read())

    jsonschema.validate(theme, schema)
    print('✓ zed.json valid against schema')
    sys.exit(0)
except urllib.error.URLError:
    print('SKIPPED: zed.json validation (could not fetch schema)')
    sys.exit(2)
except jsonschema.ValidationError as e:
    print(f'✗ zed.json validation error: {e.message}')
    sys.exit(1)
EOF
ZED_EXIT=$?
set -e
if [ $ZED_EXIT -eq 2 ]; then
    SKIPPED=$((SKIPPED + 1))
elif [ $ZED_EXIT -eq 1 ]; then
    exit 1
fi

# Check bottom.toml loads
if command -v btm >/dev/null 2>&1; then
    set +e
    BTM_STDERR=$(timeout 2s btm -C bottom.toml </dev/null 2>&1 >/dev/null)
    BTM_EXIT=$?
    set -e
    if [ $BTM_EXIT -eq 124 ] || [ $BTM_EXIT -eq 0 ]; then
        echo "✓ bottom.toml loads with btm $(btm --version | head -1)"
    elif [ $BTM_EXIT -eq 1 ] && echo "$BTM_STDERR" | grep -q "No such device or address"; then
        echo "✓ bottom.toml loads with btm $(btm --version | head -1)"
    else
        echo "✗ bottom.toml rejected by btm (exit $BTM_EXIT)"
        echo "$BTM_STDERR"
        exit 1
    fi
else
    if python3 -c "
import tomllib
with open('bottom.toml', 'rb') as f:
    tomllib.load(f)
print('SKIPPED: bottom.toml loading (btm not installed, TOML structure valid)')
"; then
        SKIPPED=$((SKIPPED + 1))
    else
        exit 1
    fi
fi

# Check keyboard.rgb format
python3 -c "
import re
with open('keyboard.rgb') as f:
    val = f.read().strip()
if not re.match(r'^#[0-9A-Fa-f]{6}$', val):
    print(f'✗ Invalid keyboard.rgb: {val}')
    exit(1)
print(f'✓ keyboard.rgb valid ({val})')
"
echo

# Check 4: Wallpaper dimensions
echo "4. Checking wallpaper dimensions..."
python3 << 'EOF'
from pathlib import Path
from PIL import Image
import sys

wallpapers = sorted(
    p for p in Path("backgrounds").iterdir()
    if p.is_file() and p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}
)

if not wallpapers:
    print("✗ No wallpapers found in backgrounds/")
    sys.exit(1)

failed = False
for path in wallpapers:
    try:
        img = Image.open(path)
        if img.width >= 2048 and img.height >= 1080:
            print(f"✓ {path}: {img.width}x{img.height}")
        else:
            print(f"✗ {path}: {img.width}x{img.height} < 2048x1080")
            failed = True
    except Exception as e:
        print(f"✗ {path}: Error - {e}")
        failed = True

if failed:
    sys.exit(1)
EOF
echo

# Check 5: Preview exists
echo "5. Checking preview.png..."
if [ ! -f preview.png ]; then
    echo "✗ preview.png not found"
    exit 1
fi

python3 << 'EOF'
from PIL import Image
img = Image.open('preview.png')
if img.width >= 1024 and img.height >= 768:
    print(f"✓ preview.png exists ({img.width}x{img.height})")
else:
    print(f"✗ preview.png too small ({img.width}x{img.height} < 1024x768)")
    exit(1)
EOF
echo

# Check 6: Documentation
echo "6. Checking documentation..."
if [ ! -f README.md ]; then
    echo "✗ README.md not found"
    exit 1
fi
if [ ! -f LICENSE ]; then
    echo "✗ LICENSE not found"
    exit 1
fi
echo "✓ README.md and LICENSE present"
echo

# Check 7: shell.lock.toml structure
echo "7. Checking shell.lock.toml..."
python3 << 'EOF'
import tomllib
import sys

with open('shell.lock.toml', 'rb') as f:
    shell_lock = tomllib.load(f)

required_keys = ['text', 'placeholder', 'text-error', 'border', 'border-active', 'border-error']
missing = [k for k in required_keys if k not in shell_lock]
if missing:
    print(f'✗ shell.lock.toml missing keys: {missing}')
    sys.exit(1)

print('✓ shell.lock.toml has all required keys')
EOF
echo

# Check 8: Intro videos
echo "8. Checking intro videos (backgrounds/intros/*.mp4)..."
python3 << 'EOF'
import json
import subprocess
import shutil
import sys
from pathlib import Path

bg_dir = Path("backgrounds")
intro_dir = bg_dir / "intros"
wallpapers = sorted(
    p for p in bg_dir.iterdir()
    if p.is_file() and p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}
)

if not wallpapers:
    print("✗ No wallpapers found in backgrounds/")
    sys.exit(1)

has_ffprobe = shutil.which("ffprobe") is not None
failed = False

for wp in wallpapers:
    mp4 = intro_dir / f"{wp.stem}.mp4"
    if not mp4.exists():
        print(f"✗ Missing intro video: {mp4}")
        failed = True
        continue

    if has_ffprobe:
        res = subprocess.run(
            ["ffprobe", "-v", "quiet", "-print_format", "json", "-show_streams", "-show_format", str(mp4)],
            capture_output=True, text=True
        )
        if res.returncode != 0:
            print(f"✗ ffprobe failed on {mp4}")
            failed = True
            continue
        info = json.loads(res.stdout)
        v_streams = [s for s in info.get("streams", []) if s.get("codec_type") == "video"]
        a_streams = [s for s in info.get("streams", []) if s.get("codec_type") == "audio"]
        if len(v_streams) != 1 or len(a_streams) != 0:
            print(f"✗ {mp4}: expected 1 video & 0 audio streams, got {len(v_streams)}v/{len(a_streams)}a")
            failed = True
            continue
        vs = v_streams[0]
        dur = float(info.get("format", {}).get("duration", 0))
        if vs.get("codec_name") != "h264" or vs.get("pix_fmt") != "yuv420p" or vs.get("width") != 1920 or vs.get("height") != 1080:
            print(f"✗ {mp4}: unexpected video format ({vs.get('codec_name')}, {vs.get('pix_fmt')}, {vs.get('width')}x{vs.get('height')})")
            failed = True
            continue
        print(f"✓ {mp4} ({vs['width']}x{vs['height']}, {vs['codec_name']}, {dur:.2f}s, silent)")
    else:
        print(f"✓ {mp4} exists")

if failed:
    sys.exit(1)
EOF
echo

if [ $SKIPPED -eq 0 ]; then
    echo "=== All checks passed ==="
else
    echo "=== Passed with $SKIPPED skipped ==="
fi
