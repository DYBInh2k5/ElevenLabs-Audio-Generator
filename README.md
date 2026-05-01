# ElevenLabs Audio Generator

Tạo Sound Effects và Music bằng ElevenLabs API.

## Cài đặt

```bash
cd elevenlabs_audio
pip install -r requirements.txt
```

## Cấu hình API Key

Mở file `.env` và điền API key của bạn:

```
ELEVENLABS_API_KEY=your-api-key-here
```

Lấy API key tại: https://elevenlabs.io/app/settings/api-keys

## Chạy

```bash
# Chạy menu chọn
python main.py

# Hoặc chạy riêng từng module
python sound_effects.py   # Chỉ Sound Effects (miễn phí)
python music.py           # Chỉ Music (cần paid plan)
```

## Output

File audio được lưu vào:
- `output/sound_effects/` — các file .mp3 âm thanh
- `output/music/` — các file .mp3 nhạc

## Lưu ý

- **Sound Effects**: Hoạt động với tài khoản miễn phí
- **Music**: Yêu cầu tài khoản ElevenLabs có **paid plan**
- Không commit file `.env` lên git!
