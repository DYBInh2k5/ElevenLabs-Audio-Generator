"""
Sound Effects Generation — ElevenLabs
Tạo âm thanh phi giọng nói: ambience, Foley, UI sounds, cinematic impacts
"""

import os
from pathlib import Path
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs

load_dotenv()

client = ElevenLabs(api_key=os.getenv("ELEVENLABS_API_KEY"))

OUTPUT_DIR = Path("output/sound_effects")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def generate_sound_effect(
    prompt: str,
    filename: str,
    duration_seconds: float = 5.0,
    prompt_influence: float = 0.7,
) -> Path:
    """
    Tạo một sound effect từ text prompt.

    Args:
        prompt: Mô tả âm thanh cần tạo (càng cụ thể càng tốt)
        filename: Tên file output (không cần đuôi .mp3)
        duration_seconds: Độ dài âm thanh (giây)
        prompt_influence: Mức độ bám sát prompt (0.0 - 1.0)
                          Thấp = sáng tạo hơn, Cao = bám sát prompt hơn

    Returns:
        Path đến file đã lưu
    """
    print(f"🔊 Đang tạo: {prompt[:60]}...")

    audio = client.text_to_sound_effects.convert(
        text=prompt,
        duration_seconds=duration_seconds,
        prompt_influence=prompt_influence,
    )

    output_path = OUTPUT_DIR / f"{filename}.mp3"
    with open(output_path, "wb") as f:
        for chunk in audio:
            f.write(chunk)

    print(f"   ✅ Đã lưu: {output_path}")
    return output_path


def main():
    print("=" * 50)
    print("🎧 Sound Effects Generator")
    print("=" * 50)

    # --- Ví dụ 1: Ambient loop (nhạc nền môi trường) ---
    generate_sound_effect(
        prompt="A seamless nighttime forest ambience with crickets, distant owls, and a soft wind bed",
        filename="forest_night_ambient",
        duration_seconds=8.0,
        prompt_influence=0.5,  # Thấp hơn để có biến tấu tự nhiên
    )

    # --- Ví dụ 2: UI Sound (app/game) ---
    generate_sound_effect(
        prompt="Short clean mobile success chime with modern glass texture",
        filename="ui_success_chime",
        duration_seconds=1.5,
        prompt_influence=0.9,  # Cao để bám sát mô tả
    )

    # --- Ví dụ 3: Cinematic impact ---
    generate_sound_effect(
        prompt="Heavy cinematic metal door slam with a long industrial reverb tail",
        filename="cinematic_door_slam",
        duration_seconds=4.0,
        prompt_influence=0.8,
    )

    # --- Ví dụ 4: Thunder / Thời tiết ---
    generate_sound_effect(
        prompt="Thunder rumbling in the distance, deep low frequency, fading slowly",
        filename="thunder_distant",
        duration_seconds=6.0,
        prompt_influence=0.7,
    )

    print("\n✅ Hoàn thành! Kiểm tra thư mục output/sound_effects/")


if __name__ == "__main__":
    main()
