import sys
from pathlib import Path
from PIL import Image  # pip install pillow

def load_diagram(path):
    path = Path(path)
    with Image.open(path) as img:
        if img.format not in ("PNG", "JPEG"):
            raise ValueError(f"Expected PNG or JPEG, got {img.format}")
        media_type, size = Image.MIME[img.format], img.size
    return path.read_bytes(), media_type, size

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python load_diagram.py <image>")
    data, media_type, (width, height) = load_diagram(sys.argv[1])
    print(f"Loaded {media_type}, {width}x{height} px, {len(data)} bytes")