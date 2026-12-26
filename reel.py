"""Render an original motion-card sequence from a local storyboard."""
import argparse, json, math, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

FPS=24
INK='#11243b'
MINT='#60e7bc'

def plan(script,manifest=None):
    scenes=script['scenes']
    if not 1<=len(scenes)<=60:
        raise ValueError('需要 1 到 60 个分镜')
    if manifest is not None and len(manifest['shots'])!=len(scenes):
        raise ValueError('镜头数不一致')
    frames=[]
    for i,s in enumerate(scenes):
        d=float(s['seconds'] if manifest is None else manifest['shots'][i]['duration'])
        if not .5<=d<=30 or not 0<=float(s['percent'])<=100:
            raise ValueError('时长或百分比超出范围')
        for k in ('title','caption'):
            if not isinstance(s[k],str) or not s[k].strip() or not s[k].isprintable() or any(x in s[k] for x in ('<','>')) or len(s[k])>120:
                raise ValueError('文案为空、过长或含控制字符或尖括号')
        frames.append(round(d*FPS))
    return frames

def stamp(frame):
    seconds,ms=divmod(round(frame*1000/FPS),1000)
    minutes,sec=divmod(seconds,60)
    return f'{minutes//60:02}:{minutes%60:02}:{sec:02},{ms:03}'

def lines(text,font,width,limit):
    rows=['']
    for c in text:
        if font.getlength(rows[-1]+c)>width:
            if c in '。，、！？；：,!?）' and rows[-1]:
                rows.append(rows[-1][-1])
                rows[-2]=rows[-2][:-1]
            else:
                rows.append('')
        rows[-1]+=c
    if len(rows)>limit:
        raise ValueError('文字超出安全区，请缩短文案')
    return '\n'.join(rows)

def render(script,out,font,wide=False,manifest=None,wav=None):
    frames=plan(script,manifest)
    w,h=(960,540) if wide else (540,960)
    fonts=[ImageFont.truetype(str(font),s) for s in (18,42,26,76)]
    small,large,body,digit=fonts
    texts=[(lines(s['title'],large,w-96,2),lines(s['caption'],body,w-96,2))
           for s in script['scenes']]
    if wav:
        import wave
        with wave.open(str(wav),'rb') as f:
            if f.getnframes()/f.getframerate()>sum(frames)/FPS+.001:
                raise ValueError('旁白超过成片长度')
    out.mkdir(parents=True,exist_ok=False)
    args=['ffmpeg','-v','error','-nostdin','-n','-f','rawvideo','-pix_fmt','rgb24',
          '-s',f'{w}x{h}','-r',str(FPS),'-i','pipe:0']
    if wav:
        args+=['-f','wav','-i',str(wav.resolve()),'-af','apad','-shortest','-c:a','aac']
    args+=['-map_metadata','-1','-c:v','libx264','-preset','veryfast','-pix_fmt','yuv420p',
           '-movflags','+faststart',str((out/'film.mp4').resolve())]
    preview=Image.new('RGB',(w//2*min(3,len(frames)),h//2*math.ceil(len(frames)/3)),INK)
    subs=[]
    start=0
    with subprocess.Popen(args,stdin=subprocess.PIPE) as proc:
        for i,(s,n) in enumerate(zip(script['scenes'],frames)):
            title,caption=texts[i]
            subs.append(f"{i+1}\n{stamp(start)} --> {stamp(start+n)}\n{caption}\n\n")
            base=Image.new('RGB',(w,h),INK)
            g=ImageDraw.Draw(base)
            g.text((48,32),f'FIELD NOTES     /     {i+1:02}    OF    {len(frames):02}',MINT,font=small)
            g.multiline_text((48,int(.15*h)),title,'white',font=large,spacing=5)
            y=int(h*.57)
            g.rounded_rectangle((48,y+40,w-48,y+54),7,'#34495d')
            g.multiline_text((48,int(h*.76)),caption,'#ddeafa',font=body,spacing=4)
            for j in range(n):
                im=base.copy()
                draw=ImageDraw.Draw(im)
                pct=float(s['percent'])*(1-(1-min(1,j/(n*.6)))**3)
                draw.text((48,y-70),f'{pct:.1f}%',MINT,font=digit)
                if pct:
                    draw.rounded_rectangle((48,y+40,48+(w-96)*pct/100,y+54),7,MINT)
                draw.rectangle((0,h-6,w*(start+j+1)/sum(frames),h),MINT)
                if j==n-1:
                    preview.paste(im.resize((w//2,h//2)),(i%3*(w//2),i//3*(h//2)))
                proc.stdin.write(im.tobytes())
            start+=n
        proc.stdin.close()
        if proc.wait():
            raise RuntimeError('编码失败，请检查 FFmpeg 和 libx264')
    preview.save(out/'preview.png')
    (out/'film.srt').write_text(''.join(subs),encoding='utf8')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for key in ('source','out','--manifest','--wav'):
        p.add_argument(key,type=Path)
    p.add_argument('--font',required=True)
    p.add_argument('--wide',action='store_true')
    a=p.parse_args()
    def load(path):
        return json.loads(path.read_text(encoding='utf-8-sig'))
    render(load(a.source),a.out,a.font,a.wide,load(a.manifest) if a.manifest else None,a.wav)

