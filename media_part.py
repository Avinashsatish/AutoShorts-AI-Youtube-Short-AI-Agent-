from gtts import gTTS
from moviepy import *
import os

# Load script
with open("script.txt", "r", encoding="utf-8") as f:
    script = f.read()

# Voice
tts = gTTS(text=script, lang='en')
tts.save("voice.mp3")

print("🔊 Voice created")

# Video
WIDTH = 720
HEIGHT = 1280

images = ["img1.png", "img2.png", "img3.png"]

clips = []
for img in images:
    if not os.path.exists(img):
        print(f"Missing {img}")
        exit()

    # ✅ NEW API
    clip = ImageClip(img).with_duration(4)

    clip = clip.resized(height=HEIGHT)
    clip = clip.cropped(x_center=clip.w/2, width=WIDTH)

    # zoom effect
    clip = clip.resized(lambda t: 1 + 0.06*t)

    clips.append(clip)

video = concatenate_videoclips(clips)

audio = AudioFileClip("voice.mp3")

# ✅ already correct
video = video.with_audio(audio)

video.write_videofile(
    "final.mp4",
    fps=30,
    codec="libx264",
    audio_codec="aac",
    bitrate="5000k"
)

print("🎬 Video created")