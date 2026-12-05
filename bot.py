
import asyncio
import os
import random

import edge_tts
import numpy as np
from PIL import Image, ImageDraw
from moviepy import ImageClip, AudioFileClip, concatenate_videoclips

WIDTH, HEIGHT = 720, 1280
FPS = 24

STORY = [
    "एक छोटे से गाँव में मोनू नाम का लड़का रहता था।",
    "एक दिन उसे जंगल में एक जादुई पेड़ मिला।",
    "पेड़ ने उसे एक अनोखा रहस्य बताया।",
    "मोनू ने अपनी समझदारी से पूरे गाँव को बचाया।",
    "उस दिन सभी ने मोनू की बहादुरी की तारीफ की।"
]

def make_scene(index):
    colors = [
        (35, 90, 130),
        (40, 110, 85),
        (100, 70, 130),
        (130, 85, 45),
        (40, 80, 120)
    ]

    img = Image.new("RGB", (WIDTH, HEIGHT), colors[index])
    draw = ImageDraw.Draw(img)

    # Sun
    draw.ellipse((470, 120, 610, 260), fill=(255, 220, 90))

    # Ground
    draw.rectangle((0, 900, WIDTH, HEIGHT), fill=(35, 120, 65))

    # Cartoon tree
    draw.rectangle((320, 620, 390, 950), fill=(110, 65, 30))
    draw.ellipse((230, 420, 480, 700), fill=(30, 160, 70))

    # Cartoon character
    draw.ellipse((100, 690, 230, 820), fill=(255, 190, 120))
    draw.rectangle((125, 810, 205, 1030), fill=(40, 100, 220))

    # Brand
    draw.text((35, 45), "LAZY ZEROX", fill="white")

    return np.array(img)

async def create_video():
    os.makedirs("videos", exist_ok=True)

    await edge_tts.Communicate(
        " ".join(STORY),
        voice="hi-IN-MadhurNeural"
    ).save("voice.mp3")

    audio = AudioFileClip("voice.mp3")
    scene_duration = audio.duration / len(STORY)

    scenes = []

    for i in range(len(STORY)):
        image = make_scene(i)
        scene = ImageClip(image).with_duration(scene_duration)
        scenes.append(scene)

    video = concatenate_videoclips(scenes, method="compose")
    video = video.with_audio(audio)

    video.write_videofile(
        "videos/lazy_zerox_story.mp4",
        fps=FPS,
        codec="libx264",
        audio_codec="aac"
    )

    video.close()
    audio.close()

    print("LAZY ZEROX video created successfully!")

if __name__ == "__main__":
    asyncio.run(create_video())
