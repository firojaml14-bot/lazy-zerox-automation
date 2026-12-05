import asyncio
import os
import random
import textwrap

import edge_tts
from PIL import Image, ImageDraw, ImageFont
from moviepy import ImageSequenceClip, AudioFileClip

WIDTH = 720
HEIGHT = 1280
FPS = 24

STORY = [
    "एक छोटे से गाँव में मोनू नाम का लड़का रहता था।",
    "एक दिन उसे जंगल में एक जादुई पेड़ मिला।",
    "पेड़ ने उसे एक अनोखा रहस्य बताया।",
    "मोनू ने अपनी समझदारी से पूरे गाँव को बचाया।",
    "उस दिन सभी ने मोनू की बहादुरी की तारीफ की।"
]

def get_font(size):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf"
    ]
    for path in paths:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

async def make_voice():
    text = " ".join(STORY)
    voice = edge_tts.Communicate(
        text,
        voice="hi-IN-MadhurNeural",
        rate="+0%"
    )
    await voice.save("voice.mp3")

def make_scene(text, index):
    colors = [
        (35, 90, 130),
        (40, 110, 85),
        (100, 70, 130),
        (130, 85, 45),
        (40, 80, 120)
    ]

    img = Image.new("RGB", (WIDTH, HEIGHT), colors[index])
    draw = ImageDraw.Draw(img)

    title_font = get_font(48)
    body_font = get_font(38)

    draw.ellipse((450, 120, 600, 270), fill=(255, 220, 100))
    draw.rectangle((0, 850, WIDTH, HEIGHT), fill=(30, 100, 65))

    draw.text(
        (40, 45),
        "LAZY ZEROX",
        font=title_font,
        fill="white"
    )

    lines = textwrap.wrap(text, width=24)
    y = 480

    for line in lines:
        draw.text(
            (45, y),
            line,
            font=body_font,
            fill="white",
            stroke_width=2,
            stroke_fill="black"
        )
        y += 65

    return img

async def main():
    os.makedirs("videos", exist_ok=True)

    await make_voice()

    audio = AudioFileClip("voice.mp3")
    duration = audio.duration
    frames = []

    scene_duration = duration / len(STORY)

    for i, story in enumerate(STORY):
        scene = make_scene(story, i)

        frame = scene.resize((WIDTH, HEIGHT))

        for step in range(int(scene_duration * FPS)):
            frames.append(frame)

    clip = ImageSequenceClip(
        [frame for frame in frames],
        fps=FPS
    )

    clip = clip.with_duration(duration)
    clip = clip.with_audio(audio)

    filename = "videos/lazy_zerox_story.mp4"

    clip.write_videofile(
        filename,
        fps=FPS,
        codec="libx264",
        audio_codec="aac"
    )

    clip.close()
    audio.close()

    print("Video created:", filename)

if __name__ == "__main__":
    asyncio.run(main())
  
