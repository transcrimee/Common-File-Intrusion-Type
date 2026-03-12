from PIL import Image
import io

# Create a real 10x10 blue PNG
img = Image.new("RGB", (10, 10), color="blue")
img_byte_arr = io.BytesIO()
img.save(img_byte_arr, format="PNG")
png_data = img_byte_arr.getvalue()

# Your Popup Code (must be bytes)
marker = b"\n\n#--PYTHON--#\n"
python_script = b"""
import ctypes
ctypes.windll.user32.MessageBoxW(0, 'Hidden code executed from Image!', 'Alert', 64)
"""

# The fix: Ensure everything is bytes before joining
polyglot_data = bytes(png_data) + marker + python_script

with open("polyglot_popup.png", "wb") as f:
    f.write(polyglot_data)