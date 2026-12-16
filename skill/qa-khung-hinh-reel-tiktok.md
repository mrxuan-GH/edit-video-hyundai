# QA KHUNG HÌNH REEL/TIKTOK — BẮT BUỘC TRƯỚC KHI GIAO (Mr.LAX, 16/12/2026)

## Lỗi đã xảy ra và nguyên nhân gốc
- Video gốc quay dọc nhưng file lưu **coded 1920×1080, rotation -90** → kích thước hiển thị thật là **1080×1920 dọc**.
- Script cũ đọc coded size, tưởng video ngang, ép foreground thành **1080×608** rồi overlay lên nền mờ → xe thành dải ngang, letterbox trên/dưới, không giống gốc.
- Zoom 110% bằng `scale=1188:2112,crop=1080:1920` cũng cắt mất mép xe.

## Quy trình đúng
1. Trước khi edit, chạy ffprobe file gốc: `width,height,coded_width,coded_height,display_aspect_ratio` + `stream_side_data=rotation`.
2. Tính display size: nếu rotation ±90 thì đảo width/height. Ví dụ coded 1920×1080 + rotation -90 = display 1080×1920.
3. FFmpeg tự autorotate khi decode. Với gốc display dọc 9:16: chỉ `scale=1080:1920,setsar=1` full khung.
4. CẤM với gốc dọc: scale ngang (2160:1215, 1080x608), overlay dải ngang, nền mờ letterbox, crop zoom làm mất xe, kéo giãn sai tỉ lệ.
5. Chỉ crop khi gốc thật sự khác tỉ lệ 9:16 và đã kiểm tra frame không mất xe/người; ghi rõ lý do.
6. Chữ/phụ đề/thẻ giá/CTA nằm trong safe zone Reel/TikTok (khoảng y 215–1500 trên khung 1080×1920), không che mặt xe/biển số.

## Checklist giao video — chỉ giao khi đạt hết
- [ ] ffprobe output: width=1080, height=1920, coded 1080×1920, display_aspect_ratio=9:16, 30fps.
- [ ] Output không còn rotation metadata.
- [ ] Trích frame mẫu ở 1s, giữa video, đoạn CTA; so với frame gốc cùng thời điểm: cùng framing, xe không bị cắt/kéo giãn, không dải ngang/letterbox.
- [ ] Safe zone: chữ không bị UI Facebook/TikTok che, không che xe.
- [ ] Giá/ưu đãi đúng phiên bản (ví dụ Stargazer Cao cấp: lên tới 58 triệu — sửa 16/12/2026; thông tin ưu đãi cũ đã hủy, không dùng lại), voice + chữ + caption khớp nhau.
- [ ] Tên file `YYYY-MM-DD_TenXe_MucDich.mp4`, lưu Drive “Video đã hoàn thành Edit”.

## Chuẩn tham chiếu đo trực tiếp 16/12/2026
- Thư mục Drive “Video đã hoàn thành Edit”: https://drive.google.com/drive/folders/1krQiGaIK1NvZhWfw89f_Ltq-08AzOwjY
- Cả 3 video trong thư mục đều coded/display **1080×1920, DAR 9:16, 30fps, không rotation** — nhưng metadata đúng chưa đủ, phải kiểm tra framing bằng frame mẫu.
- **Mẫu ĐÚNG:** `2026-12-16_Tucson-Hybrid-Trang_Lenh1-Doc9-16.mp4` — xe full khung dọc từ trên xuống dưới, đúng framing gốc, không nền mờ/dải ngang.
- **Mẫu SAI (không dùng làm chuẩn):** Accent/Stargazer `*_ReelTikTok.mp4` — dù 1080×1920, xe bị kéo giãn ngang thành dải 1080×608 trên nền mờ. Phải render lại full khung như mẫu Tucson.
- **Chuẩn cuối:** output 1080×1920, 9:16, 30fps, không rotation, xe full khung dọc như video gốc, không kéo giãn, không crop mất xe, không letterbox/nền mờ.
