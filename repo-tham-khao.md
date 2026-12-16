# Repo GitHub hay về edit video ngắn (tham khảo 15/12/2026)
- FFmpeg: nền tảng cắt/ghép/crop/chèn phụ đề, đang dùng.
- faster-whisper / WhisperX: phụ đề tự động theo từng từ.
- auto-editor: tự cắt đoạn im lặng.
- PySceneDetect: tìm điểm cắt cảnh.
- MoviePy: edit video bằng Python.
- Remotion: dựng video bằng React, phụ đề động đẹp, lưu ý giấy phép công ty.
- ShortGPT, AI-Youtube-Shorts-Generator: tự tạo shorts từ video dài.
- Ultimate-Video-Editing-Skills: bộ skill edit cho AI code editor.
- awesome-ai-shorts: danh sách công cụ video ngắn.
Ưu tiên cho Page Hyundai: FFmpeg + faster-whisper + auto-editor + PySceneDetect.
- remotion-ui, Repo2Reels, agent-video-editor, awesome-ai-video-for-creators, awesome-tiktok-tools: tham khảo template/hook/caption. Bộ Lexus/Lexington car dealer templates là trả phí, không cài khi chưa mua.

## Cập nhật tuần 16/12/2026
- **pysubs2** (MIT, pure Python, không dependency): tạo/sửa file phụ đề có style từ mốc từng từ của faster-whisper. Đã cài thử bản 1.9.1 trong thư mục tách biệt và kiểm tra import thành công — công cụ nhẹ duy nhất được cài đợt này.
- **Be Vietnam Pro** (SIL OFL 1.1): font đủ dấu tiếng Việt cho phụ đề/thẻ giá, dùng thương mại miễn phí; máy hiện mới có DejaVu, cần tải từ nguồn chính thức kèm file giấy phép trước khi thành font chuẩn.
- **pycaps** (`francozanardi/pycaps`, MIT): phụ đề động style CSS + template; tải model Whisper ở lần đầu nên test riêng, chưa thay pipeline hiện tại.
- **librosa** (`librosa/librosa`, ISC): xuất mốc nhịp nhạc để cắt cảnh theo beat; nặng (nhiều thư viện khoa học), test riêng và kiểm lệch nửa/đôi nhịp.
- **ffmpeg-concat / gl-transitions** (MIT): chuyển cảnh OpenGL (directionalwipe, circleopen...); cần biên dịch native, từng hiệu ứng có thể có giấy phép riêng — tham khảo, mặc định vẫn xfade của FFmpeg.
- **stable-ts** (`jianfch/stable-ts`, MIT): mốc từng từ ổn định hơn nhưng nặng; faster-whisper đã đủ, chưa cài.
- **rembg** (`danielgatis/rembg`, code MIT): tách nền ảnh xe. Cảnh báo: model mặc định BRIA RMBG-2.0 cần thỏa thuận trả phí thương mại; chỉ test với model mở như BiRefNet (MIT), ghi rõ model đã dùng.
- **Real-ESRGAN** (BSD-3-Clause) upscale ảnh xe / **Upscayl** (AGPL-3.0): tham khảo, test riêng, không làm sai màu/chi tiết xe thật.
- **ClipsAI** (`clipsai/clipsai`, MIT): không dùng — gần như ngừng bảo trì từ đầu 2024, cần token Hugging Face, pipeline nặng, hợp video người nói hơn video xe.
- Chi tiết áp dụng: `form-pro/12-phu-de-dong-cat-theo-nhip.md`.
