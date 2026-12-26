"""Choose existing assets for the current Kaliningrad time. No network required."""

import re
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
ZONE = ZoneInfo("Europe/Kaliningrad")
SCENE = re.compile(
    r'(?<=assets/)(?:dawn|day|dusk|night)(?=(?:-light|-still|-mobile(?:-still)?)?\.svg")'
)


def phase(hour):
    if 5 <= hour < 9:
        return "dawn"
    if 9 <= hour < 16:
        return "day"
    if 16 <= hour < 22:
        return "dusk"
    return "night"


def update(now, root=ROOT):
    path = root / "README.md"
    body = path.read_bytes().decode("utf-8")
    target = phase(now.astimezone(ZONE).hour)
    result, count = SCENE.subn(target, body)
    if count != 5:
        raise ValueError(f"Expected five banner variants, found {count}")
    for file in re.findall(r'"\./(assets/[^"]+)"', result):
        if not (root / file).is_file():
            raise FileNotFoundError(file)
    if result != body:
        path.write_bytes(result.encode("utf-8"))
    return target


if __name__ == "__main__":
    print(update(datetime.now(ZONE)))
