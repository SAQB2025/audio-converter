import sys
import subprocess
from pathlib import Path


# Asking for the file
input_file = Path(input("Enter the MP4 file: "))

# Checking if the file exists:
if not input_file.is_file() or input_file.suffix.lower() != ".mp4":
    print("Please enter a valid MP4 file")
    sys.exit()

# Changing the file extension
output_file = input_file.with_suffix(".mp3")

# Checking if the file already exists
if output_file.exists():
    overwrite_option = input(f"{output_file} already exists \nDo you want to overwrite it? (y/n): ")
    if overwrite_option.lower() != "y":
        sys.exit()
    output_file.unlink()
          
# Executing ffmpeg to do the conversion
result = subprocess.run(["ffmpeg", "-i", input_file, output_file]) 
# 0 = all good, other result = there's some problem

if result.returncode == 0:
    print("Conversion completed successfully!")
else:
    print("Conversion failed")