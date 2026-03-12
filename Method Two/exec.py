import os
import time

def run_from_img(path):
    os.startfile(path) 

    with open(path, "rb") as f:
        time.sleep(5)
        content = f.read()
        marker = b"#--PYTHON--#"
        if marker in content:
            script_start = content.find(marker) + len(marker)
            exec(content[script_start:].decode())

run_from_img("polyglot_popup.png")
