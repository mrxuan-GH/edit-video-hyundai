# Form 12 – Phụ đề động từng từ + cắt theo nhịp nhạc

Cập nhật: **16/12/2026** (rà soát GitHub/web hằng tuần).
Áp dụng kèm **Form 11 – Form chuẩn Mr.LAX**, không thay cấu trúc Hook → bằng chứng → giá → CTA.

## Mục tiêu

- Phụ đề hiện theo từng từ/cụm ngắn, người xem tắt tiếng vẫn theo kịp.
- Cảnh cắt rơi đúng nhịp nhạc nền, video xe trông "pro" hơn mà không cần hiệu ứng nặng.
- Chữ tiếng Việt đủ dấu, không vỡ font ở tên xe và số tiền.

## Quy trình

1. **Lấy mốc từng từ**
   - Dùng **faster-whisper** (MIT, đã có trong bộ chuẩn) để lấy mốc thời gian từng từ.
   - Sửa tay tên xe, phiên bản và số tiền trước khi render; không tin nguyên văn bản chép tự động.
2. **Dựng file phụ đề**
   - Dùng **pysubs2** (MIT, pure Python, không dependency phụ; đã cài thử bản **1.9.1** ngày 16/12/2026 và kiểm tra import thành công) để tạo/sửa file phụ đề có style từ mốc từng từ.
   - Mỗi dòng tối đa **5–7 từ**; từ khóa và số tiền tô **vàng**, còn lại **trắng viền đen**.
   - Đặt phụ đề trong vùng an toàn, tránh phần đáy bị giao diện TikTok/Facebook che.
3. **Font tiếng Việt**
   - Ưu tiên **Be Vietnam Pro** (SIL Open Font License 1.1, hỗ trợ đầy đủ dấu tiếng Việt, dùng thương mại miễn phí) cho phụ đề và thẻ giá.
   - Máy hiện tại mới có DejaVu; cần tải Be Vietnam Pro từ nguồn chính thức (Google Fonts / repo của dự án) trước khi dùng làm font chuẩn, kèm giữ file giấy phép OFL.
4. **Cắt theo nhịp**
   - Khi cần cắt cảnh khớp nhạc, tham khảo **librosa** (ISC) để xuất mốc nhịp (beat) của nhạc nền CC0 rồi căn điểm cắt/chữ hiện vào mốc gần nhất.
   - librosa kéo theo nhiều thư viện khoa học, nặng máy: **chỉ test riêng**, kiểm tra nhịp có bị lệch nửa/đôi nhịp hay không trước khi áp dụng.
   - Nhạc vẫn chỉ dùng bản **CC0/không bản quyền** trong kho đã duyệt; đo nhịp không cấp quyền dùng nhạc.
5. **Chuyển cảnh**
   - Mặc định giữ **xfade 0.4s** của FFmpeg như preset hiện tại.
   - **ffmpeg-concat / gl-transitions** (MIT) có thêm chuyển cảnh OpenGL như directionalwipe, circleopen: chỉ tham khảo, chưa cài vì cần biên dịch native và từng hiệu ứng có thể có giấy phép riêng trong file của nó; kiểm tra từng hiệu ứng trước khi dùng.

## Công cụ đã rà soát nhưng chưa cài

- **pycaps** (`francozanardi/pycaps`, MIT): phụ đề động style bằng CSS, có template sẵn; lần đầu dùng sẽ tải model Whisper nên test riêng trong môi trường tách biệt, chưa thay pipeline faster-whisper hiện tại.
- **stable-ts** (`jianfch/stable-ts`, MIT): ổn định mốc từng từ, nhưng kéo theo Whisper gốc nặng; faster-whisper đã đáp ứng nhu cầu hiện tại.
- **rembg** (`danielgatis/rembg`, code MIT): tách nền ảnh xe làm thẻ giá/thumbnail. **Cảnh báo giấy phép model:** model mặc định BRIA RMBG-2.0 cần thỏa thuận trả phí cho thương mại; nếu test phải chọn model giấy phép mở như BiRefNet (MIT) và ghi rõ model đã dùng. Chưa cài vì nặng (ONNX/model lớn).
- **Real-ESRGAN** (BSD-3-Clause): upscale ảnh xe mờ; **Upscayl** là AGPL-3.0. Chỉ tham khảo, test riêng, không upscale làm sai màu/chi tiết xe thật.
- **ClipsAI** (`clipsai/clipsai`, MIT): cắt video dài + reframe 9:16 theo người nói, nhưng gần như không còn bảo trì từ đầu 2024, cần token Hugging Face và pipeline nặng, hợp video nói chuyện hơn video xe: **không dùng** cho Page Hyundai.

## Checklist an toàn

- Chỉ cài bản miễn phí/mã nguồn mở, kiểm giấy phép **cả code lẫn model/font/nhạc** trước khi dùng thương mại.
- Không mua template trả phí, không dùng nhạc bản quyền.
- Tool nặng (model AI, ONNX, thư viện khoa học lớn) test riêng, không cài thẳng vào máy làm việc gây lag.
- Giá/ưu đãi trong phụ đề và thẻ giá chỉ lấy từ bảng xác thực của Mr.LAX (TL H/TL V), không bịa số.
