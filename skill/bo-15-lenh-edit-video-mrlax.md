# Bộ Skill 15 Lệnh Edit Video — Mr.LAX

> Nguồn: Mr.LAX gửi ngày 16/12/2026. Lưu nguyên văn để dùng lâu dài cho edit video Hyundai / VinFast / affiliate.
> Chuẩn xuất mặc định: **Reel/TikTok dọc 9:16, 1080×1920, 30fps, MP4 H.264 + AAC**, chữ/phụ đề trong vùng an toàn (tránh UI trên/dưới), Hook 0–3 giây, 1 CTA.

---

## Nguyên văn 15 form của Mr.LAX

### CẮT VÀ CHUYỂN KHUNG
1. Cắt hết các khoảng lặng dài hơn 0,4 giây, chuyển khung dọc 9:16 giữ mặt người nói ở giữa, mỗi đoạn cắt zoom cận 110% xen kẽ, thêm tiêu đề chữ vàng to ở trên "<TIÊU ĐỀ>", cân đều âm lượng giọng. Xuất MP4.
2. Cắt video này thành 3 clip ngắn 20-30 giây, mỗi clip là 1 ý trọn vẹn, đặt tên file theo nội dung. Xuất 3 file MP4.
3. Chuyển video ngang này sang dọc 9:16: phần trên là video gốc thu nhỏ, phần dưới nền đen ghi tiêu đề "<TIÊU ĐỀ>" chữ trắng to. Xuất MP4.
4. Bỏ 3 giây đầu và 2 giây cuối, tăng tốc toàn bộ lên 1,1 lần nhưng giữ cao độ giọng, xuất MP4.
5. Ghép các video mình gửi theo thứ tự tên file, mỗi chỗ nối có chuyển cảnh mờ 0,3 giây, cân âm lượng bằng nhau. Xuất MP4.

### CHỮ, NHẠC, HÌNH
6. Thêm dòng chữ "<CÂU HOOK>" to ở giữa màn hình trong 2 giây đầu, chữ trắng viền đen, rồi mờ dần.
7. Thêm thanh tiến trình màu vàng chạy ở mép dưới video suốt thời lượng.
8. Ghép nhạc nền mình gửi kèm, giảm nhạc xuống -20 dB khi có giọng nói, tăng lại ở đoạn không nói. Xuất MP4.
9. Chèn logo mình gửi ở góc phải trên, rộng 12% khung, mờ 80%.
10. Tăng sáng 10%, tăng tương phản nhẹ, làm màu ấm hơn một chút cho da đẹp, xuất MP4.
11. Thêm khung kết 3 giây cuối nền đen ghi "Theo dõi để xem phần 2" chữ vàng.

### TIỆN ÍCH
12. Xuất 1 ảnh bìa 9:16 từ khung hình đẹp nhất (mặt rõ, mắt mở), thêm chữ "<TIÊU ĐỀ>" to ở trên.
13. Tách âm thanh ra file MP3 và lọc bớt tiếng ồn nền.
14. Làm bản GIF 6 giây đầu, rộng 480 px, để gửi duyệt nhanh.
15. Giảm dung lượng video xuống dưới 50 MB nhưng vẫn giữ nét 1080p, xuất MP4.

---

## Khi nào dùng từng lệnh + thông số chuẩn

### A. Cắt và chuyển khung

| # | Lệnh | Khi dùng | Thông số chuẩn |
|---|------|----------|----------------|
| 1 | Cắt lặng + dọc 9:16 + zoom 110% | Video người nói/review dài, nhiều khoảng lặng | Cắt lặng **>0,4s** (auto-editor `--margin 0.2s` hoặc silenceremove); crop/scale **1080×1920** giữ mặt giữa khung; mỗi đoạn cắt xen kẽ zoom **100% ↔ 110%**; tiêu đề **chữ vàng to** phía trên (safe zone); loudnorm **-14 LUFS** |
| 2 | Cắt 3 clip 20–30s | Video dài nhiều ý, cần loạt Reel | Mỗi clip **20–30s**, 1 ý trọn vẹn, Hook riêng 3s đầu; tên file theo nội dung: `YYYY-MM-DD_<NoiDung>_clip01.mp4` |
| 3 | Ngang → dọc, tiêu đề dưới | Video ngang showroom/lái thử | Canvas **1080×1920**; trên: video gốc thu nhỏ 1080×608; dưới: nền đen + tiêu đề **chữ trắng to**; hoặc nền mờ khi xe là chủ thể |
| 4 | Bỏ đầu/cuối + tốc độ 1.1x | Video thừa đầu/cuối, nhịp chậm | Trim **3s đầu, 2s cuối**; `setpts=PTS/1.1` + `atempo=1.1` giữ cao độ giọng |
| 5 | Ghép nhiều video + crossfade | Nhiều clip ngắn cùng chủ đề | Thứ tự tên file; **xfade/acrossfade 0,3s** mỗi chỗ nối; loudnorm từng clip trước khi ghép |

### B. Chữ, nhạc, hình

| # | Lệnh | Khi dùng | Thông số chuẩn |
|---|------|----------|----------------|
| 6 | Chữ Hook 2s đầu | Mọi Reel bán hàng | Chữ **trắng viền đen**, to giữa màn hình, **2s đầu** rồi fade out 0,3s; Hook = xe + ưu đãi/trả trước |
| 7 | Thanh tiến trình vàng | Video >20s, giữ chân xem hết | Progress bar **vàng** mép dưới (trên safe zone TikTok), chạy suốt thời lượng |
| 8 | Nhạc nền ducking | Có giọng nói + nhạc | Nhạc **-20 dB khi có giọng**, tăng lại đoạn không nói (sidechaincompress/ducking); nhạc CC0, đổi loại nhạc theo xe |
| 9 | Logo góc phải trên | Nhận diện Page/thương hiệu | Logo rộng **12% khung** (~130px), góc phải trên, **mờ 80%** (alpha 0.8) |
| 10 | Màu ấm, sáng +10% | Video tối, da/xe xỉn màu | `eq=brightness=0.04:contrast=1.05:saturation=1.08`, ấm nhẹ `colorbalance`; giữ màu xe thật |
| 11 | Khung kết 3s | Video series/phần 2 | **3s cuối** nền đen, chữ vàng "Theo dõi để xem phần 2"; hoặc CTA comment từ khóa cho video bán hàng |

### C. Tiện ích

| # | Lệnh | Khi dùng | Thông số chuẩn |
|---|------|----------|----------------|
| 12 | Ảnh bìa 9:16 | Cover Reel/TikTok | Khung đẹp nhất (mặt rõ, mắt mở/xe rõ), **1080×1920**, chữ tiêu đề to phía trên |
| 13 | Tách MP3 lọc ồn | Lấy giọng làm phụ đề/podcast | MP3 192kbps; lọc ồn `afftdn` + highpass 80Hz + loudnorm |
| 14 | GIF duyệt nhanh | Gửi Mr.LAX duyệt nhanh | **6s đầu**, rộng **480px**, 12–15fps, palette tối ưu |
| 15 | Nén <50MB giữ 1080p | File quá nặng để đăng/gửi | H.264 CRF 23–26, preset slow, AAC 128k, faststart; kiểm tra **<50MB**, giữ **1080p** |

---

## Quy tắc chung khi áp dụng

- **Chuẩn Reel/TikTok:** 9:16, 1080×1920, 30fps, MP4, phụ đề/chữ trong safe zone, Hook 0–3s, 1 CTA.
- **Âm thanh:** loudnorm -14 LUFS, nhạc CC0 nhỏ dưới giọng, ducking -20 dB.
- **Hình:** xe thật/người thật, không kéo giãn, không sai màu xe, kiểm chính tả tên xe.
- **Giá/ưu đãi:** chỉ dùng số Mr.LAX xác thực (TL H / TL V), không bịa trả trước/góp.
- **Kết hợp lệnh:** các lệnh ghép được với nhau, ví dụ 1+6+7+8+10 là combo Reel chuẩn; 2+12 cho loạt clip; 5+11 cho video series.
- **Script mẫu:** `skill/preset-15-lenh-ffmpeg.sh` trong repo này.
