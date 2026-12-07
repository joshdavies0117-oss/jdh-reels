#!/usr/bin/env python3
"""Assemble the 30-second Even Gogo spot from the generated clips with ffmpeg."""
import subprocess, os, sys
D = os.path.dirname(os.path.abspath(__file__))
V = os.path.join(D, '..', 'voices')
S = os.path.join(D, 'sfx')
OUT = os.path.join(D, '..', 'out')
os.makedirs(OUT, exist_ok=True)
W, H, FPS = 1920, 1080, 25
BLUE = '0x0057b8'

inputs = []
def inp(path, *opts):
    inputs.append((list(opts), path)); return len(inputs) - 1

# --- video sources ---
i_s1 = inp(f'{D}/y21.mp4')
i_c = inp(f'{D}/y22.mp4')
i_t = inp(f'{D}/y23.mp4')
i_f = inp(f'{D}/y24.mp4')
i_m = inp(f'{D}/y25.mp4')
i_w = inp(f'{D}/v26.mp4')
i_g = inp(f'{D}/y27.mp4')
Y29P = os.environ.get('Y29', f'{D}/y29.mp4')
i_e = inp(Y29P)
i_k10 = inp(f'{D}/k10.png', '-loop', '1', '-t', '4.24')
i_logo = inp(f'{D}/s7_logo.mp4')  # INTRODUCING + logo, drawn by logo_end.py

f = []
def seg(i, a, b, label, extra=''):
    f.append(f'[{i}:v]trim={a}:{b},setpts=PTS-STARTPTS,fps={FPS}{extra}[{label}]')

# S1: vertical selfie over blurred, blue-tinted copy of itself (0-4 s)
seg(i_s1, 0, 4, 's1src')
f.append('[s1src]split[s1a][s1b]')
f.append(f'[s1a]scale={W}:-2,crop={W}:{H},boxblur=30:3,eq=brightness=-0.12:saturation=0.7[s1bg]')
f.append(f'[s1b]scale=-2:{H}[s1fg]')
f.append('[s1bg][s1fg]overlay=(W-w)/2:0,setsar=1[S1]')

# S2: montage, four phone tiles on Econet-blue (4-13 s -> local 0-9 s)
TW, TH, GAP = 440, 782, 32
Y = (H - TH) // 2
xs = [32 + k * (TW + GAP) for k in range(4)]
# (input, [(src_a, src_b), ...], local start)
tiles = [
    (i_c, [(0.35, 2.45)], 0.0),
    (i_t, [(0.25, 1.95), (3.2, 4.24)], 2.1),
    (i_f, [(0.85, 3.25)], 4.85),
    (i_m, [(2.2, 4.0)], 7.25),
]
f.append(f'color=c={BLUE}:s={W}x{H}:r={FPS}:d=9[s2bg]')
prev = 's2bg'
for k, (i, parts, start) in enumerate(tiles):
    labs = []
    for j, (a, b) in enumerate(parts):
        lab = f't{k}p{j}'; seg(i, a, b, lab, f',scale={TW}:{TH}'); labs.append(f'[{lab}]')
    if len(labs) > 1:
        f.append(''.join(labs) + f'concat=n={len(labs)}:v=1:a=0[t{k}c]')
    else:
        f.append(f'{labs[0]}null[t{k}c]')
    hold = 9 - start
    f.append(f'[t{k}c]tpad=stop_mode=clone:stop_duration={hold},trim=0:{hold},fade=t=in:st=0:d=0.15,'
             f'setpts=PTS-STARTPTS+{start}/TB[t{k}]')
    f.append(f'[{prev}][t{k}]overlay={xs[k]}:{Y}:enable=\'gte(t,{start})\':eof_action=pass[m{k}]')
    prev = f'm{k}'
f.append(f'[{prev}]setsar=1[S2]')

# S3 wave (13-17), S4 veranda (17-22), S6 '100% made with AI' card (22-26), S7 INTRODUCING + logo (26-30)
seg(i_w, 0, 4, 'S3', f',scale={W}:{H},setsar=1')
seg(i_g, 0, 5, 'S4', f',scale={W}:{H},setsar=1')
seg(i_e, 0, 4.24, 's6v', f',scale={W}:{H}')
f.append(f'[{i_k10}:v]crop=990:294:18:376,scale=1000:-2,format=rgba,fade=t=in:st=0.3:d=0.4:alpha=1,setpts=PTS-STARTPTS[k10]')
f.append('[s6v][k10]overlay=70:(H-h)/2-60:shortest=1,setsar=1,format=yuv420p,settb=AVTB[S6]')
seg(i_logo, 0, 4, 'S7', ',setsar=1,format=yuv420p,settb=AVTB')
f.append('[S1][S2][S3][S4]concat=n=4:v=1:a=0,format=yuv420p[pa]')
# 0.24 s dip to white from Gogo's card into the logo ending (card is 4.24 s, so the cut still lands at 26.0)
f.append('[S6][S7]xfade=transition=fadewhite:duration=0.24:offset=4.0[pb]')
f.append('[pa][pb]concat=n=2:v=1:a=0,format=yuv420p[vout]')

# --- audio ---
aud = []  # (path, start_sec, gain_db)
def A(path, at, gain=0.0): aud.append((path, at, gain))
A(f'{D}/y21.mp4', 0.0)                       # Gogo: Hello? ... (synced)
A(f'{D}/y22.mp4', 4.0 - 0.35, 0)             # conductor (track starts at clip 0)
A(f'{D}/y23.mp4', 6.1 - 0.25, 0)             # Tinashe whisper
A(f'{V}/L04.wav', 7.6, 0)                    # Mum: Absolutely not! (off camera)
A(f'{D}/y24.mp4', 8.85 - 0.85, 0)            # farmer
A(f'{D}/y25.mp4', 11.25 - 2.2, 0)            # tailor
A(f'{D}/y27.mp4', 17.0, 0)                   # Gogo teaches (synced)
A(f'{V}/L08.wav', 21.8, -2)                 # Tinashe: Gogo...
A(Y29P, 22.0, 0)                             # Gogo: Me? AI? ... (synced)
A(f'{V}/L09.wav', 27.45, 0)                   # Tinashe VO: Zimbabwe AI Institute. Everyone's invited.
for name, at, g in [('whoosh', 3.95, -8), ('whoosh', 6.05, -10), ('whoosh', 8.8, -10), ('whoosh', 11.2, -10),
                    ('thunder', 10.45, -4), ('cheer', 12.9, -6), ('whoosh', 25.9, -12), ('bass', 25.8, -4),
                    ('tap', 2.9, -6), ('shimmer', 28.3, -14)]:
    p = f'{S}/{name}.mp3'
    if os.path.exists(p): A(p, at, g)

# Speech segments are cut to the windows actually used on screen.
cuts = {f'{D}/y22.mp4': (0.35, 2.45), f'{D}/y24.mp4': (0.85, 3.35), f'{D}/y25.mp4': (2.2, 4.24),
        f'{D}/y21.mp4': (0, 4.0), f'{V}/L08.wav': (0, 1.2), f'{D}/y27.mp4': (0, 5.0), Y29P: (0, 4.24)}
alabels = []
for n, (p, at, g) in enumerate(aud):
    i = inp(p)
    a, b = cuts.get(p, (None, None))
    tr = f'atrim={a}:{b},asetpts=PTS-STARTPTS,' if a is not None else ''
    if p.endswith('y23.mp4'):
        tr = 'atrim=0.25:1.95,asetpts=PTS-STARTPTS,'
    at2 = at + (a or 0) if a is not None else at
    if p.endswith('y23.mp4'): at2 = 6.1
    f.append(f'[{i}:a]{tr}aformat=sample_rates=48000:channel_layouts=stereo,volume={g}dB,'
             f'adelay={int(at2*1000)}:all=1[a{n}]')
    alabels.append(f'[a{n}]')
dialog = ''.join(alabels) + f'amix=inputs={len(alabels)}:normalize=0:dropout_transition=0[dlg]'
f.append(dialog)
music = os.path.join(D, 'music.mp3')
if os.path.exists(music):
    i = inp(music)
    # The generated bed drops at 8.5 s, not 13 s, so it is cut into sections:
    # (src_a, src_b, place_at, gain_db). Short fades hide the joins at scene cuts.
    # (src_a, src_b, place_at, gain_db, fade_out_s)
    MSEG = [(0.0, 8.5, 4.5, -2, 0.12),     # mbira intro under the montage, drop lands at 13 s
            (8.5, 12.5, 13.0, 0, 0.12),    # the drop: the wave
            (0.5, 8.3, 17.0, -6, 0.8),     # soft mbira under the veranda and Gogo's card, out by 24.8 s
            (7.1, 11.1, 26.0, 0, 0.12)]    # mbira under INTRODUCING, drop lands with the logo at 27.4 s
    f.append(f'[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit={len(MSEG)}' +
             ''.join(f'[mi{k}]' for k in range(len(MSEG))))
    mlabs = []
    for k, (a, b, at, g, fo) in enumerate(MSEG):
        d = b - a
        f.append(f'[mi{k}]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.06,afade=t=out:st={d-fo}:d={fo},'
                 f'volume={g}dB,adelay={int(at*1000)}:all=1[ms{k}]')
        mlabs.append(f'[ms{k}]')
    f.append(''.join(mlabs) + f'amix=inputs={len(MSEG)}:normalize=0:dropout_transition=0,volume=-6dB[mus]')
    # Duck the music under dialogue with sidechain compression.
    f.append('[dlg]asplit[dlg1][dlg2]')
    f.append('[mus][dlg2]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=300[musd]')
    f.append('[dlg1][musd]amix=inputs=2:normalize=0[mix]')
else:
    f.append('[dlg]anull[mix]')
f.append('[mix]atrim=0:30,afade=t=out:st=29.55:d=0.45,loudnorm=I=-16:TP=-1.5:LRA=11[aout]')

cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y']
for opts, p in inputs:
    cmd += opts + ['-i', p]
cmd += ['-filter_complex', ';'.join(f), '-map', '[vout]', '-map', '[aout]',
        '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-r', str(FPS),
        '-c:a', 'aac', '-b:a', '192k', '-t', '30', '-movflags', '+faststart', f'{OUT}/even-gogo-30s.mp4']
r = subprocess.run(cmd)
sys.exit(r.returncode)
