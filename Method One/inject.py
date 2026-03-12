import zipfile
import os

video_in = "File hg/Snapinsta.mp4"
secret_file = "File hg/popup_script.py"
output_file = "File hg/Snapinsta_fake.mp4"

# 1. Create a copy of the video to work on
with open(video_in, "rb") as f:
    video_data = f.read()

with open(output_file, "wb") as f:
    f.write(video_data)

# 2. Append a ZIP archive to the END of the video file
# The 'a' (append) mode is key for polyglots in Python's zipfile module
with zipfile.ZipFile(output_file, mode='a') as zf:
    # Add your python script or any other file into the hidden ZIP
    zf.write(secret_file, arcname="hidden_script.py")

print(f"Polyglot created: {output_file}")