import os
import subprocess

VideoFolder = "Videos"

videos = [f for f in os.listdir(VideoFolder) if f.endswith(('.mp4', ".mov", ".avi", ".mkv"))]

if not videos:
    print("No se encontraron videos en el folder.")
    exit()

print("Videos disponibles:")
for v in videos:
    print("-",v)

for video in videos:
    input_path = os.path.join(VideoFolder, video)
    output_path = os.path.join(VideoFolder, f"{os.path.splitext(video)[0]}_converted.mp4")
    
    print(f"Convirtiendo {video} a MP4")
    
    command = [
        "ffmpeg",
        "-i", input_path,
        "-vcodec", "libx264",
        "-acodec", "aac",
        output_path
    ]
    
    subprocess.run(command, shell=True)
    
    print(f"Conversion completa: {output_path}")