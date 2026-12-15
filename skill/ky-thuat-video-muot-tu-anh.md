# Kỹ thuật làm video mượt từ hình ảnh
- Ken Burns: zoom chậm 1.00 -> 1.06 hoặc ngược lại, pan nhẹ, upscale ảnh trước để tránh rung zoompan.
- Crossfade xfade 0.4-0.5s giữa các ảnh, offset = thời gian tích lũy - thời gian chuyển cảnh.
- 30fps, mỗi ảnh 3-4s, cắt theo nhịp nhạc, phụ đề hiện theo lời nói.
- Nhạc CC0: RezaParsian/free-sfx-bgm-pack (9 BGM + SFX, CC0, không Content ID), đã tải tại ~/workspace/edit-video-music-cc0. Ưu tiên bgm_upbeat_vlog, bgm_tech_explainer, bgm_hook_loop_8s, bgm_ambient_underscore. Âm lượng nhạc 0.20-0.28 dưới giọng nói.
- Nguồn nhạc khác: Pixabay Music, Mixkit, YouTube Audio Library, kiểm tra giấy phép từng bài trước khi dùng.
