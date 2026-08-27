import subprocess

result = subprocess.run(["ffmpeg", "-i", "Shirokuma Cafe.mp4", "Shirokuma Cafe.mp3"]) #ffmpeg -i filename.mp4 filename.mp3

print(f"Result: {result.returncode}")