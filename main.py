import sys
import subprocess
from pathlib import Path


# Asking for the file
def get_input_file():
    return Path(input("Enter the MP4 file: "))

# Checking if the file exists:
def checking_existence(input_file):
    if input_file.is_file() and input_file.suffix.lower() == ".mp4":
        # Changing the file extension
        output_file = input_file.with_suffix(".mp3")
    else:
        print("Please enter a valid MP4 file")
        sys.exit()
    return output_file

# Checking if the file already exists
def checking_overwriting(output_file):
    if output_file.exists():
        overwrite_option = input(f"{output_file} already exists \nDo you want to overwrite it? (y/n): ")
        if overwrite_option.lower() != "y":
            sys.exit()
          
# Executing ffmpeg to do the conversion
def conversion(input_file, output_file):
    temp_file = output_file.with_name(output_file.stem + ".temp.mp3")

    result = subprocess.run(["ffmpeg", "-i", input_file, temp_file]) 

    if result.returncode == 0:
        temp_file.replace(output_file)
    else:
        temp_file.unlink()
    return result

def main():
    input_file = get_input_file()
    output_file = checking_existence(input_file)
    checking_overwriting(output_file)

    # 0 = all good, other result = there's some problem
    if conversion(input_file, output_file).returncode == 0:
        print("Conversion completed successfully!")
    else:
        print("Conversion failed")

if __name__ == "__main__":
    main()