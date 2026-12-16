#!/usr/bin/env bash
# Preset FFmpeg mẫu cho Bộ 15 lệnh Edit Video Mr.LAX (16/12/2026)
# Dùng: bash preset-15-lenh-ffmpeg.sh <lệnh 1-15> <input> <output> [tham số thêm]
# Chuẩn Reel/TikTok: 9:16 1080x1920 30fps. Chỉ là mẫu an toàn, kiểm tra trước khi đăng.
set -euo pipefail
CMD="${1:?thiếu số lệnh 1-15}"; IN="${2:?thiếu input}"; OUT="${3:?thiếu output}"; EXTRA="${4:-}"
FONT="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
case "$CMD" in
1) # Cắt lặng >0.4s (dùng auto-editor nếu có) + dọc 9:16 + loudnorm; zoom 110% xen kẽ làm ở bước dựng cảnh
   ffmpeg -y -i "$IN" -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,drawtext=fontfile=$FONT:text='$EXTRA':fontsize=64:fontcolor=yellow:borderw=3:x=(w-text_w)/2:y=140" -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:v libx264 -crf 20 -c:a aac -b:a 160k "$OUT" ;;
2) # Cắt clip 20-30s: EXTRA = "start:duration"
   START="${EXTRA%%:*}"; DUR="${EXTRA##*:}"
   ffmpeg -y -ss "$START" -i "$IN" -t "$DUR" -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30" -af "loudnorm=I=-14" -c:v libx264 -crf 20 -c:a aac "$OUT" ;;
3) # Ngang -> dọc, trên video thu nhỏ, dưới nền đen + tiêu đề trắng
   ffmpeg -y -i "$IN" -filter_complex "[0:v]scale=1080:608,fps=30[v];color=black:1080x1920[bg];[bg][v]overlay=0:0,drawtext=fontfile=$FONT:text='$EXTRA':fontsize=72:fontcolor=white:x=(w-text_w)/2:y=900" -af "loudnorm=I=-14" -c:v libx264 -crf 20 -c:a aac -shortest "$OUT" ;;
4) # Bỏ 3s đầu 2s cuối + tốc độ 1.1 giữ cao độ (cần biết duration để trim cuối chính xác)
   ffmpeg -y -ss 3 -i "$IN" -vf "setpts=PTS/1.1,fps=30" -af "atempo=1.1,loudnorm=I=-14" -c:v libx264 -crf 20 -c:a aac "$OUT" ;;
5) # Ghép + crossfade 0.3s: dùng xfade giữa 2 file; nhiều file lặp lại từng cặp
   echo "Ghép nhiều file: dùng ffmpeg xfade=transition=fade:duration=0.3:offset=<thời điểm nối> + acrossfade=d=0.3, loudnorm từng clip trước." ;;
6) # Chữ Hook trắng viền đen giữa màn hình 2s đầu, mờ dần
   ffmpeg -y -i "$IN" -vf "drawtext=fontfile=$FONT:text='$EXTRA':fontsize=76:fontcolor=white:borderw=4:x=(w-text_w)/2:y=(h-text_h)/2:alpha='if(lt(t,1.7),1,max(0,1-(t-1.7)/0.3))':enable='lt(t,2)'" -c:a copy "$OUT" ;;
7) # Thanh tiến trình vàng mép dưới (cần duration: EXTRA=giây)
   ffmpeg -y -i "$IN" -vf "drawbox=x=0:y=ih-14:w='iw*t/$EXTRA':h=14:color=yellow:t=fill" -c:a copy "$OUT" ;;
8) # Nhạc nền ducking -20dB khi có giọng: EXTRA=file nhạc
   ffmpeg -y -i "$IN" -i "$EXTRA" -filter_complex "[1:a]volume=0.5[m];[m][0:a]sidechaincompress=threshold=0.02:ratio=8:attack=50:release=400[duck];[0:a][duck]amix=inputs=2:duration=first,loudnorm=I=-14" -c:v copy -shortest "$OUT" ;;
9) # Logo góc phải trên rộng 12% mờ 80%: EXTRA=file logo
   ffmpeg -y -i "$IN" -i "$EXTRA" -filter_complex "[1:v]scale=iw*0.12:-1,format=rgba,colorchannelmixer=aa=0.8[logo];[0:v][logo]overlay=W-w-30:30" -c:a copy "$OUT" ;;
10) # Sáng +10%, tương phản nhẹ, màu ấm
   ffmpeg -y -i "$IN" -vf "eq=brightness=0.04:contrast=1.05:saturation=1.08,colorbalance=rs=0.05:bs=-0.05" -c:a copy "$OUT" ;;
11) # Khung kết 3s nền đen chữ vàng (ghép sau video chính)
   ffmpeg -y -f lavfi -i "color=black:1080x1920:d=3:r=30" -vf "drawtext=fontfile=$FONT:text='Theo dõi để xem phần 2':fontsize=72:fontcolor=yellow:x=(w-text_w)/2:y=(h-text_h)/2" -f lavfi -i anullsrc -t 3 -c:v libx264 -c:a aac -shortest "$OUT" ;;
12) # Ảnh bìa 9:16: EXTRA=giây lấy khung
   ffmpeg -y -ss "${EXTRA:-1}" -i "$IN" -frames:v 1 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" "$OUT" ;;
13) # Tách MP3 lọc ồn
   ffmpeg -y -i "$IN" -vn -af "highpass=f=80,afftdn,loudnorm=I=-14" -c:a libmp3lame -b:a 192k "$OUT" ;;
14) # GIF 6s đầu rộng 480px
   ffmpeg -y -i "$IN" -t 6 -vf "fps=12,scale=480:-1:flags=lanczos,split[s0][s1];[s0]palettegen[p];[s1][p]paletteuse" "$OUT" ;;
15) # Nén <50MB giữ 1080p
   ffmpeg -y -i "$IN" -vf "scale=1080:1920:force_original_aspect_ratio=decrease,fps=30" -c:v libx264 -crf 25 -preset slow -c:a aac -b:a 128k -movflags +faststart "$OUT" ;;
*) echo "Lệnh phải từ 1 đến 15"; exit 1 ;;
esac
echo "Xong: $OUT"
