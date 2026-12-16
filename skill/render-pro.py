#!/usr/bin/env python3
"""Preset pro Mr.LAX: nen mo + Ken Burns + xfade + zoom punch + karaoke + SFX CC0 + loudnorm.
Dung FFmpeg filters (LGPL), nhac/SFX CC0 tu edit-video-music-cc0."""
import subprocess, os, sys
os.chdir(os.path.expanduser('~/workspace/video-hd-goc-2026-12-16'))
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
MUS = os.path.expanduser('~/workspace/edit-video-music-cc0/audio-pack/mp3/bgm/bgm_upbeat_vlog.mp3')
SFX = os.path.expanduser('~/workspace/edit-video-music-cc0/audio-pack/mp3/sfx')
TOTAL, SEG, XF = 32.0, 6.72, 0.4   # 5 seg, 4 xfade -> 32s

CARS = {
 'tucson': dict(src='IMG_3302.MOV', voice='voice-tucson-hybrid.mp3',
   out='2026-12-16_Tucson-Hybrid-Trang_ProEdit.mp4',
   cuts=[1, 20, 30, 55, 1], title='TUCSON HYBRID TRẮNG', hook='ƯU ĐÃI THÁNG 12: 80 TRIỆU',
   price=['Giá niêm yết: 1.089 tỷ', 'Ưu đãi tháng 12/2026: 80 triệu'],
   cta='Comment "TUCSON"', disc='Ưu đãi T12/2026 - Chi tiết theo tỉnh, liên hệ đại lý',
   subs=[(0.3,3.6,'Anh chị ơi, Tucson Hybrid trắng'),(3.6,6.3,'tại Hyundai Long An'),
         (6.3,9.1,'Giá niêm yết 1.089 tỷ'),(9.1,13.2,'Tháng 12 ưu đãi 80 triệu'),
         (13.2,17.4,'Inbox em báo giá lăn bánh theo tỉnh')]),
 'accent': dict(src='IMG_3303.MOV', voice='voice-accent-at-tieu-chuan.mp3',
   out='2026-12-16_Accent-AT-TieuChuan-Trang_ProEdit.mp4',
   cuts=[1, 12, 28, 42, 1], title='ACCENT AT TIÊU CHUẨN TRẮNG', hook='ƯU ĐÃI TỚI 59 TRIỆU',
   price=['Giá sau giảm: 430,4 triệu', 'Chưa gồm chi phí lăn bánh'],
   cta='Comment "ACCENT"', disc='Giá sau giảm, chưa gồm lăn bánh - Liên hệ đại lý',
   subs=[(0.3,3.5,'Anh chị ơi, Accent AT tiêu chuẩn trắng'),(3.5,9.5,'Tháng 12 ưu đãi tới 59 triệu'),
         (9.5,12.6,'Giá sau giảm 430,4 triệu'),(12.6,15.1,'Inbox em báo giá lăn bánh theo tỉnh')]),
 'stargazer': dict(src='IMG_3301.MOV', voice='voice-stargazer-cao-cap-do.mp3',
   out='2026-12-16_Stargazer-CaoCap-Do_ProEdit.mp4',
   cuts=[1, 15, 28, 40, 1], title='STARGAZER CAO CẤP ĐỎ', hook='ƯU ĐÃI TỚI 138 TRIỆU',
   price=['Ưu đãi tới: 138 triệu', '7 chỗ rộng rãi cho gia đình'],
   cta='Comment "STARGAZER"', disc='Ưu đãi tới, theo phiên bản - Liên hệ đại lý',
   subs=[(0.3,5.7,'Anh chị ơi, Stargazer cao cấp đỏ'),(5.7,8.7,'Tháng 12 ưu đãi tới 138 triệu'),
         (8.7,11.3,'7 chỗ rộng rãi cho gia đình'),(11.3,13.5,'Inbox em báo giá lăn bánh theo tỉnh')]),
}

def esc(t): return t.replace('\\','\\\\').replace(':','\\:').replace("'","\\'").replace('%','\\%')

def dt(text, size, color, y, t0, t1, box='black@0.5', pop=False):
    fs = f"'{size}+14*exp(-max(t-{t0},0)*7)'" if pop else str(size)
    return (f"drawtext=fontfile={F}:text='{esc(text)}':fontsize={fs}:fontcolor={color}"
            f":borderw=3:bordercolor=black:box=1:boxcolor={box}:boxborderw=16"
            f":x=(w-text_w)/2:y={y}:alpha='if(lt(t,{t0}+0.25),(t-{t0})/0.25,1)'"
            f":enable='between(t,{t0},{t1})'")

def render(c):
    fc = []
    for i, st in enumerate(c['cuts']):
        zoom = "min(1+0.0016*on,1.16)" if i == 0 else "min(1+0.0009*on,1.09)"  # punch Hook / Ken Burns
        fc.append(f"[0:v]trim={st}:{st+SEG},setpts=PTS-STARTPTS,fps=30,split=2[bg{i}][fg{i}]")
        fc.append(f"[bg{i}]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
                  f"gblur=sigma=42,eq=brightness=-0.16:saturation=1.05[b{i}]")
        fc.append(f"[fg{i}]scale=2160:1215,zoompan=z='{zoom}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
                  f":d=1:s=1080x608:fps=30,eq=saturation=1.13:contrast=1.05:brightness=0.01,"
                  f"unsharp=5:5:0.6[f{i}]")
        fc.append(f"[b{i}][f{i}]overlay=0:560,setsar=1[s{i}]")
    # xfade chain
    prev, off = 's0', SEG - XF
    for i in range(1, 5):
        fc.append(f"[{prev}][s{i}]xfade=transition=fade:duration={XF}:offset={off:.2f}[x{i}]")
        prev, off = f'x{i}', off + SEG - XF
    texts = [
        dt(c['title'], 66, 'white', 170, 0, 4.5, pop=True),
        dt(c['hook'], 62, 'yellow', 285, 0.25, 7, box='red@0.78', pop=True),
        dt(c['price'][0], 60, 'white', 1300, 18, 24.5),
        dt(c['price'][1], 56, 'yellow', 1410, 18.4, 24.5),
        dt(c['cta'], 66, 'yellow', 1300, 24.5, 32, pop=True),
        dt('Nhận bảng lăn bánh + trả góp', 54, 'white', 1415, 24.8, 32),
        dt('Hotline/Zalo 0937.863.862', 54, 'white', 1520, 25.1, 32),
        dt(c['disc'], 32, 'white', 1810, 0, 32, box='black@0.35'),
    ] + [dt(t, 56, 'white', 1210, a, b, pop=True) for a, b, t in c['subs']]
    fc.append(f"[{prev}]" + ','.join(texts) + ',vignette=PI/5,format=yuv420p[vout]')
    # audio: voice + music ducked + SFX pops at hook/price/CTA + loudnorm
    fc.append('[1:a]adelay=300|300,apad,atrim=0:32[voice]')
    fc.append('[2:a]atrim=0:32,volume=0.16,afade=t=out:st=30:d=2[music]')
    fc.append('[3:a]adelay=200|200,volume=0.5[sfx1]')          # impact hook
    fc.append('[4:a]adelay=6300|6300,volume=0.35[sfx2]')      # whoosh transition
    fc.append('[5:a]asplit=2[pop1][pop2]')
    fc.append('[pop1]adelay=17900|17900,volume=0.45[sfx3]')   # pop price card
    fc.append('[pop2]adelay=24400|24400,volume=0.45[sfx4]')   # pop CTA
    fc.append('[voice][music][sfx1][sfx2][sfx3][sfx4]amix=inputs=6:duration=first:'
              'dropout_transition=0,loudnorm=I=-14:TP=-1.5:LRA=11[aout]')
    cmd = ['ffmpeg','-y','-v','error','-i',c['src'],'-i',c['voice'],'-i',MUS,
           '-i',f'{SFX}/impact_bright.mp3','-i',f'{SFX}/rewind_sweep.mp3',
           '-i',f'{SFX}/pop_bubble.mp3',
           '-filter_complex',';\n'.join(fc),'-map','[vout]','-map','[aout]','-t','32',
           '-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p',
           '-c:a','aac','-b:a','160k','-movflags','+faststart',c['out']]
    print('RENDER', c['out'], flush=True)
    subprocess.run(cmd, check=True)
    print('OK', c['out'], os.path.getsize(c['out'])//1024, 'KB')

for k in (sys.argv[1:] or list(CARS)):
    render(CARS[k])
