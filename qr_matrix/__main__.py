from pathlib import Path
from .QRCode import QRCode

code = QRCode(Path(__file__).with_name("example.txt"), "01/02/2024")
print(f"Pixels: {code.data.get_pixels()}")
for row in code.data.data:
    print("".join(map(str, row)))
