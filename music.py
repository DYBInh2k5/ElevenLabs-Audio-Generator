"""
Music Generation — ElevenLabs
Tạo nhạc AI: nhạc nền, nhạc cụ, bài hát
Lưu ý: Yêu cầu tài khoản ElevenLabs có paid plan
"""

import os
from pathlib import Path
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs

load_dotenv()

client = ElevenLabs(api_key=os.getenv("ELEVENLABS_API_KEY"))

OUTPUT_DIR = Path("output/music")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def compose_simple(
    prompt: str,
    filename: str,
    duration_ms: int = 30000,
    force_instrumental: bool = True,
) -> Path:
    """
    Cách 1: Tạo nhạc nhanh từ prompt (đơn giản nhất).

    Args:
        prompt: Mô tả nhạc (mood, nhạc cụ, tempo, thể loại)
        filename: Tên file output
        duration_ms: Độ dài tính bằng milliseconds (30000 = 30 giây)
        force_instrumental: True = chỉ nhạc cụ, False = có thể có lời

    Returns:
        Path đến file đã lưu
    """
    print(f"🎵 [Simple] Đang tạo: {prompt[:60]}...")

    audio = client.music.compose(
        prompt=prompt,
        music_length_ms=duration_ms,
        force_instrumental=force_instrumental,
    )

    output_path = OUTPUT_DIR / f"{filename}.mp3"
    with open(output_path, "wb") as f:
        for chunk in audio:
            f.write(chunk)

    print(f"   ✅ Đã lưu: {output_path}")
    return output_path


def compose_with_plan(
    prompt: str,
    filename: str,
    duration_ms: int = 60000,
) -> Path:
    """
    Cách 2: Tạo nhạc có cấu trúc (intro, verse, chorus...).
    Dùng khi cần kiểm soát từng đoạn nhạc.

    Args:
        prompt: Mô tả nhạc
        filename: Tên file output
        duration_ms: Độ dài tính bằng milliseconds

    Returns:
        Path đến file đã lưu
    """
    print(f"🎼 [With Plan] Đang tạo plan cho: {prompt[:60]}...")

    # Bước 1: Tạo composition plan (cấu trúc bài nhạc)
    plan = client.music.composition_plan.create(
        prompt=prompt,
        music_length_ms=duration_ms,
    )

    # In ra cấu trúc bài nhạc để xem
    print("   📋 Cấu trúc bài nhạc:")
    if hasattr(plan, "sections") and plan.sections:
        for section in plan.sections:
            duration_sec = getattr(section, "duration_ms", 0) / 1000
            print(f"      - {section.name}: {duration_sec:.1f}s")
    if hasattr(plan, "positive_global_styles"):
        print(f"   🎨 Styles: {', '.join(plan.positive_global_styles or [])}")

    # Bước 2: Generate audio từ plan
    print("   🎵 Đang render audio...")
    audio = client.music.compose(
        composition_plan=plan,
        music_length_ms=duration_ms,
        respect_sections_durations=True,
    )

    output_path = OUTPUT_DIR / f"{filename}.mp3"
    with open(output_path, "wb") as f:
        for chunk in audio:
            f.write(chunk)

    print(f"   ✅ Đã lưu: {output_path}")
    return output_path


def compose_detailed(
    prompt: str,
    filename: str,
    duration_ms: int = 60000,
) -> Path:
    """
    Cách 3: Lấy cả audio + metadata cùng lúc.
    Dùng khi app cần biết thông tin về bài nhạc vừa tạo.

    Args:
        prompt: Mô tả nhạc
        filename: Tên file output
        duration_ms: Độ dài tính bằng milliseconds

    Returns:
        Path đến file đã lưu
    """
    print(f"📊 [Detailed] Đang tạo: {prompt[:60]}...")

    result = client.music.compose_detailed(
        prompt=prompt,
        music_length_ms=duration_ms,
    )

    # In metadata nếu có
    if hasattr(result, "json") and result.json:
        print(f"   📊 Metadata: {result.json}")

    output_path = OUTPUT_DIR / f"{filename}.mp3"
    if hasattr(result, "audio") and result.audio:
        with open(output_path, "wb") as f:
            f.write(result.audio)
    else:
        # Fallback nếu audio là stream
        with open(output_path, "wb") as f:
            for chunk in result:
                f.write(chunk)

    print(f"   ✅ Đã lưu: {output_path}")
    return output_path


def main():
    print("=" * 50)
    print("🎵 Music Generator")
    print("⚠️  Yêu cầu ElevenLabs paid plan")
    print("=" * 50)

    # --- Cách 1: Nhanh nhất, chỉ cần prompt ---
    compose_simple(
        prompt="Upbeat electronic track with synth leads, energetic, 120 BPM",
        filename="electronic_upbeat",
        duration_ms=30000,
        force_instrumental=True,
    )

    # --- Cách 2: Có cấu trúc intro/verse/chorus ---
    compose_with_plan(
        prompt="Peaceful ambient track with soft piano, nature sounds, meditative mood",
        filename="ambient_peaceful",
        duration_ms=60000,
    )

    # --- Cách 3: Lấy audio + metadata ---
    compose_detailed(
        prompt="Cinematic orchestral score, epic, building tension, strings and brass",
        filename="cinematic_epic",
        duration_ms=45000,
    )

    print("\n✅ Hoàn thành! Kiểm tra thư mục output/music/")


if __name__ == "__main__":
    main()
