import subprocess
from pathlib import Path

input_file = Path("Shirokuma Cafe.mp4")

# Changing the file extension
output_file = input_file.with_suffix(".mp3")

# Executing ffmpeg to do the conversion
result = subprocess.run(["ffmpeg", "-i", input_file, output_file]) 

# 0 = all good, other result = there's some problem
print(f"Result: {result.returncode}")