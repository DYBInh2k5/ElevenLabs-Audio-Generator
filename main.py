"""
Main entry point — chạy cả Sound Effects và Music
"""

import sys
from sound_effects import main as run_sound_effects
from music import main as run_music


def main():
    print("🎧 ElevenLabs Audio Generator")
    print("================================")
    print("1. Sound Effects only")
    print("2. Music only (cần paid plan)")
    print("3. Cả hai")
    print()

    choice = input("Chọn (1/2/3): ").strip()

    if choice == "1":
        run_sound_effects()
    elif choice == "2":
        run_music()
    elif choice == "3":
        run_sound_effects()
        print()
        run_music()
    else:
        print("❌ Lựa chọn không hợp lệ. Chạy Sound Effects mặc định.")
        run_sound_effects()


if __name__ == "__main__":
    main()
