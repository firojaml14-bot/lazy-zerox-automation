import os
import random
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from gtts import gTTS
from moviepy import ImageClip, AudioFileClip, concatenate_videoclips

WIDTH, HEIGHT = 720, 1280
FPS = 24

STORIES = [
    {
        "title": "जादुई पेड़ का रहस्य 🌳 | LAZY ZEROX",
        "description": "एक छोटे बच्चे और जादुई पेड़ की प्यारी हिंदी कहानी।",
        "scenes": [
            "एक छोटे गाँव में मोनू नाम का बच्चा रहता था।",
            "एक दिन उसे जंगल में एक जादुई पेड़ मिला।",
            "पेड़ ने मोनू को एक खास बीज दिया।",
            "मोनू ने बीज गाँव में लगाया और सुंदर बगीचा बनाया।",
            "सभी गाँव वाले बहुत खुश हुए।"
        ]
    },
    {
        "title": "चतुर खरगोश की कहानी 🐰 | LAZY ZEROX",
        "description": "चतुराई और समझदारी सिखाने वाली हिंदी कहानी।",
        "scenes": [
            "एक जंगल में एक छोटा खरगोश रहता था।",
            "एक दिन जंगल में पानी की कमी हो गई।",
            "खरगोश ने एक पुराना कुआँ खोज लिया।",
            "उसने सभी जानवरों को वहाँ बुलाया।",
            "सभी जानवर मिलकर खुशी से रहने लगे।"
        ]
    },
    {
        "title": "ईमानदार लकड़हारा 🪓 | LAZY ZEROX",
        "description": "ईमानदारी का महत्व बताने वाली सुंदर हिंदी कहानी।",
        "scenes": [
            "एक गाँव में एक गरीब लकड़हारा रहता था।",
            "एक दिन उसे नदी के पास एक चमकदार वस्तु मिली।",
            "उसने उसे उसके असली मालिक को लौटा दिया।",
            "मालिक उसकी ईमानदारी से बहुत खुश हुआ।",
            "लकड़हारे को सबका सम्मान मिला।"
        ]
    }
]

def make_scene(index, story_index):
    colors = [
        (35, 90, 130),
        (40, 110, 85),
        (100, 70, 130),
        (130, 85, 45),
        (40, 80, 120)
    ]

    img = Image.new("RGB", (WIDTH, HEIGHT), colors[index])
    draw = ImageDraw.Draw(img)

    draw.ellipse((470, 120, 610, 260), fill=(255, 220, 90))
    draw.rectangle((0, 900, WIDTH, HEIGHT), fill=(35, 120, 65))

    draw.rectangle((320, 620, 390, 950), fill=(110, 65, 30))
    draw.ellipse((230, 420, 480, 700), fill=(30, 160, 70))

    draw.ellipse((100, 690, 230, 820), fill=(255, 190, 120))
    draw.rectangle((125, 810, 205, 1030), fill=(40, 100, 220))

    draw.text((35, 45), "LAZY ZEROX", fill="white")

    return np.array(img)

def main():
    os.makedirs("videos", exist_ok=True)

    story_index = random.randrange(len(STORIES))
    story = STORIES[story_index]

    voice_text = " ".join(story["scenes"])
    gTTS(text=voice_text, lang="hi").save("voice.mp3")

    audio = AudioFileClip("voice.mp3")
    duration = audio.duration / len(story["scenes"])

    clips = []

    for i in range(len(story["scenes"])):
        image = make_scene(i, story_index)
        clip = ImageClip(image).with_duration(duration)
        clips.append(clip)

    video = concatenate_videoclips(clips, method="compose")
    video = video.with_audio(audio)

    output = f"videos/story_{story_index}_{random.randint(1000,9999)}.mp4"

    video.write_videofile(
        output,
        fps=FPS,
        codec="libx264",
        audio_codec="aac",
        logger=None
    )

    video.close()
    audio.close()

    with open("video_metadata.txt", "w", encoding="utf-8") as f:
        f.write(story["title"] + "\n")
        f.write(story["description"])

    print("Story created:", story["title"])

if __name__ == "__main__":
    main()
    
