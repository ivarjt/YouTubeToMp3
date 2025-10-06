import os
import yt_dlp

completedVideos = [] # Store names of downloaded videos
dumpDirectory = os.path.join(os.getcwd(), 'mp3')
os.makedirs(dumpDirectory, exist_ok=True)

def my_hook(d):
    if d['status'] == 'finished':
        completedVideos.append(d['filename']) # Appends the downloaded video to completedVideos
        print(f"Done: {d['filename']}")

def dump_mp3_for(videoUrl):
    ydlOpts = {
        'format': 'bestaudio/best',
        'outtmpl': os.path.join(dumpDirectory, '%(title)s.%(ext)s'),
        'quiet': True,
        'progress_hooks': [my_hook],
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '0', # 0 For best quality in ffmpeg VBR scale
        }],
    }
    with yt_dlp.YoutubeDL(ydlOpts) as ydl:
        ydl.download([videoUrl])

playlist = str(input("Enter a YouTube Playlist: "))
print("\n")

for video in [playlist]:
    dump_mp3_for(video)

print(f"Playlist complete - {len(completedVideos)} files downloaded.")