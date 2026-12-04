"""Generate the make.fun entry for Seven-Day Desk-Break Plan."""

from __future__ import annotations

import os
from pathlib import Path

ENTRY_TEXT = "\n".join(
    [
        "7-Day Desk-Break Plan (under 4m/day, no gear, gentle & pain-free):",
        "Day 1 (10am): Sit tall 30s; 8 back shoulder rolls 45s; hands behind head chest opener 30s; gaze 20ft 30s; 4s-in/6s-out breaths x6 (60s).",
        "Day 2 (11:30am): 6 gentle chin tucks 45s; ear-to-shoulder tilt 20s/side; wrist stretch 20s/side; gaze 20ft 30s; belly breaths x6 (60s).",
        "Day 3 (2pm): Stand tall 20s; seated twist 20s/side; overhead reach 30s; cup closed eyes 30s; 4s-in/6s-out breaths x6 (60s).",
        "Day 4 (3:30pm): 8 shoulder-blade squeezes 45s; step-back calf stretch 25s/side; gaze 20ft 30s; slow nasal breaths x6 (60s).",
        "Day 5 (10:30am): 12 calf raises 45s; seated cat-cow spine arch/round x6 (60s); gaze 20ft 30s; 4s-in/6s-out breaths x6 (60s).",
        "Day 6 (1:30pm): Sit tall 30s; forearm stretch 20s/side; stand & sweep arms back 30s; blink & gaze 20ft 30s; 4s-in/6s-out breaths x6 (60s).",
        "Day 7 (4pm): Gentle march 45s; seated heel-out hamstring stretch 25s/side; 6 shoulder drops 45s; gaze 20ft 30s; 4s-in/6s-out breaths x6 (60s).",
    ]
)

MIN_CHARS = 1
MAX_CHARS = 1000


def validate_entry(text: str) -> bytes:
    """Validate gate limits, 7-day coverage, and return UTF-8 bytes."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("Entry must not be empty.")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(f"Entry length {len(text)} outside [{MIN_CHARS}, {MAX_CHARS}].")
    for day in range(1, 8):
        if f"Day {day}" not in text:
            raise ValueError(f"Missing Day {day} in plan.")
    if len(stripped.split()) < 40:
        raise ValueError("Desk-break plan unexpectedly short.")
    return text.encode("utf-8")


def write_entry(output_dir: Path, payload: bytes) -> Path:
    """Write payload deterministically with mode 0644 and verify written bytes."""
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_bytes(payload)
    os.chmod(output_path, 0o644)
    if output_path.read_bytes() != payload:
        raise RuntimeError("Written artifact verification failed.")
    return output_path


def main() -> None:
    payload = validate_entry(ENTRY_TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(output_dir, payload)


if __name__ == "__main__":
    main()
