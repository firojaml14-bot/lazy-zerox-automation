
import os
import random
import numpy as np

from PIL import Image, ImageDraw
from gtts import gTTS
from moviepy import (
    ImageClip,
    AudioFileClip,
    concatenate_videoclips
)

WIDTH, HEIGHT = 720, 1280
FPS = 24

STORIES = [
    {
        "title": "जादुई जंगल का रहस्य 🌳 | LAZY ZEROX",
        "description": "एक जादुई जंगल की रोमांचक हिंदी कहानी। #Shorts #HindiStory",
        "character": "boy",
        "scenes": [
            "एक छोटे गाँव में मोनू नाम का लड़का रहता था।",
            "एक दिन उसे जंगल में एक चमकता हुआ पेड़ दिखाई दिया।",
            "पेड़ से अचानक एक जादुई रोशनी निकली।",
            "मोनू ने जंगल के सभी जानवरों की मदद की।",
            "उस दिन से जंगल में खुशियाँ लौट आईं।"
        ]
    },
    {
        "title": "चतुर खरगोश की कहानी 🐰 | LAZY ZEROX",
        "description": "एक समझदार खरगोश की प्यारी कहानी। #Shorts #Cartoon",
        "character": "rabbit",
        "scenes": [
            "एक हरे-भरे जंगल में एक छोटा खरगोश रहता था।",
            "एक दिन जंगल में पानी की कमी हो गई।",
            "खरगोश ने पानी का एक पुराना कुआँ खोज लिया।",
            "उसने सभी जानवरों को कुएँ तक पहुँचाया।",
            "सभी जानवर खुशी से रहने लगे।"
        ]
    },
    {
        "title": "नन्ही परी की जादुई दुनिया 🧚 | LAZY ZEROX",
        "description": "एक नन्ही परी और उसकी जादुई दुनिया। #Shorts #HindiKahani",
        "character": "fairy",
        "scenes": [
            "एक सुंदर बगीचे में एक नन्ही परी रहती थी।",
            "एक दिन बगीचे के सभी फूल मुरझा गए।",
            "परी ने जादुई रोशनी से फूलों को छुआ।",
            "धीरे-धीरे पूरा बगीचा फिर से खिल उठा।",
            "सभी तितलियाँ परी के साथ नाचने लगीं।"
        ]
    }
]


def gradient_background():
    img = Image.new("RGB", (WIDTH, HEIGHT))
    pixels = img.load()

    top = random.choice([
        (35, 100, 180),
        (100, 65, 150),
        (30, 140, 120)
    ])

    bottom = (35, 150, 90)

    for y in range(HEIGHT):
        ratio = y / HEIGHT
        color = tuple(
            int(top[i] * (1-ratio) + bottom[i] * ratio)
            for i in range(3)
        )
        for x in range(WIDTH):
            pixels[x, y] = color

    return img


def draw_character(draw, kind, x=360, y=780):
    # Shadow
    draw.ellipse(
        (x-125, y+175, x+125, y+220),
        fill=(25, 65, 50)
    )

    if kind == "rabbit":
        skin = (245, 235, 220)
        shirt = (245, 150, 60)
        draw.ellipse((x-85, y-190, x-25, y-35),
                     fill=skin)
        draw.ellipse((x+25, y-190, x+85, y-35),
                     fill=skin)
    elif kind == "fairy":
        skin = (255, 205, 170)
        shirt = (180, 100, 230)
        draw.polygon(
            [(x-90, y-10), (x+90, y-10), (x, y+220)],
            fill=(210, 160, 255)
        )
        draw.ellipse((x+85, y-80, x+180, y+40),
                     fill=(210, 240, 255))
    else:
        skin = (255, 195, 145)
        shirt = (40, 110, 240)

    # Body
    draw.rounded_rectangle(
        (x-90, y, x+90, y+230),
        radius=55,
        fill=shirt
    )

    # Head
    draw.ellipse(
        (x-100, y-180, x+100, y+40),
        fill=skin
    )

    # Hair
    if kind == "boy":
        draw.ellipse(
            (x-105, y-205, x+105, y-90),
            fill=(65, 35, 20)
        )
    elif kind == "rabbit":
        draw.ellipse(
            (x-90, y-200, x+90, y-90),
            fill=(245, 235, 220)
        )
    else:
        draw.ellipse(
            (x-100, y-210, x+100, y-120),
            fill=(90, 45, 130)
        )

    # Eyes
    draw.ellipse((x-55, y-100, x-25, y-65),
                 fill="white")
    draw.ellipse((x+25, y-100, x+55, y-65),
                 fill="white")

    draw.ellipse((x-45, y-90, x-30, y-70),
                 fill=(20, 20, 20))
    draw.ellipse((x+35, y-90, x+50, y-70),
                 fill=(20, 20, 20))

    # Smile
    draw.arc(
        (x-35, y-65, x+35, y-15),
        start=0,
        end=180,
        fill=(120, 30, 30),
        width=5
    )


def make_scene(index, story):
    img = gradient_background()
    draw = ImageDraw.Draw(img)

    # Sun
    draw.ellipse(
        (500, 100, 630, 230),
        fill=(255, 220, 90)
    )

    # Hills
    draw.ellipse(
        (-100, 750, 400, 1150),
        fill=(30, 150, 70)
    )
    draw.ellipse(
        (300, 720, 850, 1150),
        fill=(45, 175, 85)
    )

    # Trees
    for tx in [80, 620]:
        draw.rectangle(
            (tx-20, 620, tx+20, 950),
            fill=(110, 65, 30)
        )
        draw.ellipse(
            (tx-100, 500, tx+100, 730),
            fill=(25, 120, 55)
        )

    # Character based on story
    draw_character(draw, story["character"])

    # Scene light effects
    for _ in range(18):
        px = random.randint(20, 700)
        py = random.randint(250, 650)
        draw.ellipse(
            (px, py, px+10, py+10),
            fill=(255, 240, 150)
        )

    draw.text(
        (35, 40),
        "LAZY ZEROX",
        fill="white",
        stroke_width=2,
        stroke_fill=(20, 20, 40)
    )

    return np.array(img)


def main():
    os.makedirs("videos", exist_ok=True)

    story = random.choice(STORIES)

    voice_text = " ".join(story["scenes"])

    gTTS(
        text=voice_text,
        lang="hi"
    ).save("voice.mp3")

    audio = AudioFileClip("voice.mp3")
    scene_duration = audio.duration / len(story["scenes"])

    clips = []

    for i in range(len(story["scenes"])):
        image = make_scene(i, story)

        clip = ImageClip(image).with_duration(scene_duration)
        clips.append(clip)

    video = concatenate_videoclips(
        clips,
        method="compose"
    )

    video = video.with_audio(audio)

    output = (
        f"videos/story_{random.randint(10000,99999)}.mp4"
    )

    video.write_videofile(
        output,
        fps=FPS,
        codec="libx264",
        audio_codec="aac",
        logger=None
    )

    video.close()
    audio.close()

    with open(
        "video_metadata.txt",
        "w",
        encoding="utf-8"
    ) as f:
        f.write(story["title"] + "\n")
        f.write(story["description"])

    print("Story created:", story["title"])


if __name__ == "__main__":
    main()
