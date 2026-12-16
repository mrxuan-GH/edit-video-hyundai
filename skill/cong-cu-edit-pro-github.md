# CÔNG CỤ EDIT PRO TỪ GITHUB – BỘ CHUẨN Mr.LAX

Cập nhật: 16/12/2026. Nguyên tắc: chỉ dùng open-source an toàn, nhẹ, không nhạc bản quyền, không cài tool nặng gây lag.

## Công cụ đã cài / đang dùng

| Công cụ | Repo | License | Việc dùng |
|---|---|---|---|
| FFmpeg filters | ffmpeg.org (GitHub mirror FFmpeg/FFmpeg) | LGPL/GPL tùy build | Nền mờ, Ken Burns zoompan, xfade, drawtext karaoke, eq/unsharp/vignette, loudnorm, SFX mix |
| Editly | mifi/editly | MIT | Dựng video từ ảnh/text/nhạc theo khai báo, batch nhiều xe |
| auto-subtitle | m1guelpf/auto-subtitle | MIT | Phụ đề tự động từ giọng nói |
| faster-whisper | SYSTRAN/faster-whisper | MIT | Lấy mốc thời gian từng đoạn thoại cho phụ đề karaoke (model tiny; sửa tay tên xe/giá) |
| MoviePy | Zulko/moviepy | MIT | Ghép/cắt video bằng Python khi cần logic phức tạp |
| auto-editor | WyattBlue/auto-editor | Unlicense | Tự cắt khoảng lặng/đoạn thừa |
| CC0 music/SFX pack | RezaParsian/free-sfx-bgm-pack | CC0 audio | Nhạc nền + SFX whoosh/pop/impact, không Content ID |
| marketingskills | coreyhaines31/marketingskills | MIT | Copywriting, Hook, SEO, caption |
| social-media-skills | social-media-skills/skills | MIT | 106 kỹ năng social/Reels, lịch nội dung |
| OpenClaudia skills | OpenClaudia/openclaudia-skills | MIT | Marketing, SEO, ads, analytics |
| free-claude-skills | rdoser13/free-claude-skills | MIT | Kịch bản video ngắn, caption, anti-slop |

## Công cụ đã săn, chưa cài (nặng / cần test riêng)

| Công cụ | Repo | License | Lý do chưa cài |
|---|---|---|---|
| NarraReel | SanTiwari07/NarraReel | MIT | Phụ đề từng chữ đẹp nhưng kéo model giọng, test riêng |
| edit-reel | MMhaidra/edit-reel | MIT | Pipeline Whisper/MediaPipe nặng, dễ lag máy |
| clipyyy | T3-Venture-Labs-Limited/clipyyy | MIT | Cắt video dài thành Shorts; hợp Vyro khi campaign mở cho VN, cần Node/uv/LLM |
| auto-captions-skill | social-media-skills/auto-captions-skill | MIT | Phụ đề nhiều khổ hình; đã có faster-whisper + drawtext thay thế |
| MoneyPrinterTurbo | harry0703/MoneyPrinterTurbo | MIT | Nặng, rủi ro nhạc/footage mặc định bản quyền |
| OpenMontage | OpenMontageInc/OpenMontage | AGPL-3.0 | License chặt, tốn API, test riêng |

## PRESET HIỆU ỨNG / ÂM THANH / CẮT GHÉP PRO (áp dụng 16/12/2026)

Script mẫu: `render-pro.py` (lưu cùng thư mục video gốc, sao lưu GitHub/Drive).

### Hình ảnh
- Nguồn ngang 16:9 → dọc 9:16 bằng **nền mờ** (gblur sigma 42, tối -0.16) + xe thật nguyên khung ở giữa, **không kéo giãn xe**.
- **Zoom punch Hook** 0–3s: zoompan 1.00 → 1.16.
- **Ken Burns mượt** các cảnh sau: 1.00 → 1.09, upscale 2160 trước zoompan để không giật.
- **Crossfade xfade 0.4s** giữa các cảnh, cảnh cuối lặp cảnh đầu để loop.
- Màu bắt mắt nhưng thật xe: saturation 1.13, contrast 1.05, unsharp nhẹ, vignette PI/5.
- Chữ **pop-in** (fontsize nảy + fade 0.25s): tiêu đề trắng, ưu đãi vàng trên nền đỏ, số tiền vàng.
- Thẻ giá 18–24.5s, thẻ CTA 24.5–32s, disclaimer nhỏ cuối màn hình suốt video.

### Phụ đề karaoke
- faster-whisper lấy mốc thoại → sửa tay tên xe/giá → drawtext từng cụm 5–7 từ, trắng viền đen, pop-in theo giọng.
- Không tin nguyên văn Whisper tiny cho tên xe/số tiền.

### Âm thanh
- Giọng nữ tự nhiên đã duyệt (hoặc giọng thật Mr.LAX khi có).
- Nhạc CC0 `bgm_upbeat_vlog` volume 0.16, fade-out 2s cuối.
- SFX CC0: impact ở Hook, whoosh ở chuyển cảnh, pop ở thẻ giá và CTA (volume 0.35–0.5).
- **Loudnorm chuẩn nền tảng:** I=-14 LUFS, TP=-1.5, LRA=11.

### Cắt ghép
- 5 cảnh × 6.72s, xfade 0.4s → đúng 32s, 1080×1920, 30fps, CRF 19, faststart.
- Cấu trúc theo form chuẩn Mr.LAX: Hook → bằng chứng → quay vòng → giá → CTA loop.
- Chỉ ghi giá/ưu đãi xác thực từ TL H/TL V; không bịa trả trước/góp tháng.

## Checklist an toàn
- Kiểm license trước khi cài; ưu tiên MIT/Apache/CC0.
- Không nhạc/footage bản quyền; không template trả phí khi chưa duyệt.
- Tool nặng (model AI lớn, MediaPipe, LLM) test riêng, không cài thẳng vào máy làm việc.
- Mỗi lần nâng cấp: lưu preset + script vào `edit-video-hyundai` và `mrlax-skills-hub`, push và verify.
