"""Render lightweight, self-hosted motion graphics for a GitHub README.

These are editable typography/UI assets. Requires Pillow; uses DejaVu fonts.
Run from any directory: python3 scripts/build_readme_motion.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets'
OUT.mkdir(exist_ok=True)
BG = '#0d1117'
RED = '#ff5058'
FG = '#e6edf3'
MUTED = '#8b949e'
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'

def save_gif(frames, durations, name):
    # One palette for all frames avoids color flicker.
    sampler = Image.new('RGB', (frames[0].width, frames[0].height * 3), BG)
    for i, frame in enumerate((frames[0], frames[len(frames)//2], frames[-1])):
        sampler.paste(frame, (0, i * frame.height))
    palette = sampler.quantize(colors=64)
    indexed = [f.quantize(palette=palette, dither=Image.Dither.NONE) for f in frames]
    indexed[0].save(OUT/name, save_all=True, append_images=indexed[1:],
                    duration=durations, loop=0, disposal=1, optimize=True)

def focus_line():
    w, h, scale = 1000, 76, 2
    font = ImageFont.truetype(MONO, 28*scale)
    prefix_font = ImageFont.truetype(MONO, 24*scale)
    phrases = ['Applied AI & generative models',
               'Computer vision & multi-agent systems',
               'AI Accelerator Architecture']
    frames, durations = [], []
    def frame(phrase, cursor=True):
        im = Image.new('RGB', (w*scale, h*scale), BG)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((2, 2, w*scale-3, h*scale-3), radius=14*scale,
                            fill=BG, outline='#30363d', width=2)
        d.text((24*scale, 20*scale), '>_', font=prefix_font, fill=RED)
        d.text((82*scale, 18*scale), phrase, font=font, fill=FG)
        x = 82*scale+d.textlength(phrase, font=font)+7*scale
        if cursor:
            d.rectangle((x, 23*scale, x+2*scale, 51*scale), fill=RED)
        return im.resize((w,h), Image.Resampling.LANCZOS)
    for phrase in phrases:
        for i in range(len(phrase)+1):
            frames.append(frame(phrase[:i])); durations.append(80)
        for _ in range(2):
            frames.extend([frame(phrase,False),frame(phrase,True)])
            durations.extend([450,450])
        for i in range(len(phrase)-1,-1,-1):
            frames.append(frame(phrase[:i])); durations.append(40)
        frames.append(frame('')); durations.append(300)
    save_gif(frames,durations,'focus-line.gif')

def inline_chip():
    w=h=72; s=3
    frames=[]
    for frame in range(36):
        im=Image.new('RGB',(w*s,h*s),BG)
        d=ImageDraw.Draw(im)
        def line(points,color,width=1.5):
            d.line([(round(x*s),round(y*s)) for x,y in points],fill=color,width=round(width*s))
        for p in (25,36,47):
            line([(p,7),(p,18)],'#81404b')
            line([(p,54),(p,65)],'#81404b')
            line([(7,p),(18,p)],'#81404b')
            line([(54,p),(65,p)],'#81404b')
        d.rounded_rectangle((18*s,18*s,54*s,54*s),radius=7*s,
                            fill='#161b22',outline=RED,width=2*s)
        for row in range(3):
            for col in range(3):
                phase=(frame/4-row-col)%9
                active=phase<2
                x=(25+col*11)*s; y=(25+row*11)*s
                color=RED if active else '#44303c'
                d.rounded_rectangle((x-3*s,y-3*s,x+3*s,y+3*s),radius=s,fill=color)
        frames.append(im.resize((w,h),Image.Resampling.LANCZOS))
    save_gif(frames,[100]*len(frames),'inline-chip.gif')


def hip_hop_turntable():
    """Decorative turntable loop; the equalizer is illustrative, not live audio."""
    width, height, scale = 600, 220, 2
    mono = ImageFont.truetype(MONO, 12*scale)
    small = ImageFont.truetype(MONO, 10*scale)
    title = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 31*scale)
    frames = []
    for index in range(48):
        phase = 2*math.pi*index/48
        im = Image.new('RGB', (width*scale,height*scale), BG)
        d = ImageDraw.Draw(im)
        def box(coords, fill, outline=None, radius=0, thickness=1):
            coords=tuple(round(v*scale) for v in coords)
            d.rounded_rectangle(coords, radius=radius*scale, fill=fill,
                                outline=outline, width=thickness*scale)
        def line(points, color, thickness=1):
            d.line([(round(x*scale),round(y*scale)) for x,y in points],
                   fill=color,width=max(1,round(thickness*scale)))
        def circle(x,y,r,fill,outline=None,thickness=1):
            coords=tuple(round(v*scale) for v in (x-r,y-r,x+r,y+r))
            d.ellipse(coords,fill=fill,outline=outline,width=thickness*scale)
        box((1,1,598,218),BG,'#30363d',14)
        box((20,20,240,199),'#161b22','#333b48',12)
        box((32,182,62,188),RED,radius=2)
        box((69,182,96,188),'#30363d',radius=2)
        for x in (207,220):
            box((x,165,x+4,187),'#30363d',radius=1)
        line([(201,174),(230,174)],'#697182',2)
        # Record grooves and a rotating label mark.
        cx,cy=116,105
        circle(cx,cy,73,'#252c38','#414a5b')
        circle(cx,cy,69,'#080b11')
        for radius in (64,59,54,49,44,39,34,29):
            circle(cx,cy,radius,None,'#262e3b')
        for offset in (0,math.pi):
            a=phase+offset
            points=[(cx+62*math.cos(a+t),cy+62*math.sin(a+t)) for t in (0,.04,.08,.12,.16,.2)]
            line(points,'#717b8b',1.5)
        circle(cx,cy,23,RED)
        circle(cx,cy,17,None,'#c83545')
        a=phase
        line([(cx+6*math.cos(a),cy+6*math.sin(a)),
              (cx+16*math.cos(a),cy+16*math.sin(a))],'#ffd6d8',3)
        circle(cx,cy,3,'#0d1117')
        # Stationary tonearm over the spinning record.
        circle(214,47,10,'#303845','#697182')
        circle(214,47,4,'#10151c')
        line([(214,47),(210,104),(171,147)],'#9ca7b7',5)
        line([(214,47),(210,104),(171,147)],'#e6edf3',1)
        line([(174,141),(163,155)],RED,6)
        circle(225,144,3,RED)
        # Typography and a restrained, looping equalizer.
        d.text((267*scale,34*scale),'OFF THE CLOCK',font=mono,fill=RED)
        d.text((264*scale,59*scale),'HIP-HOP',font=title,fill=FG)
        d.text((267*scale,108*scale),'BEATS / RHYMES / CULTURE',font=small,fill=MUTED)
        for bar in range(20):
            energy=.5+.28*math.sin(phase*2+bar*.63)+.14*math.sin(phase*3-bar*.35)
            count=max(1,min(7,round(energy*7)))
            x=268+bar*13
            for segment in range(7):
                y=181-segment*7
                box((x,y,x+7,y+4),RED if segment<count else '#25222c',radius=1)
        frames.append(im.resize((width,height),Image.Resampling.LANCZOS))
    save_gif(frames,[60]*len(frames),'hip-hop-turntable.gif')

if __name__=='__main__':
    focus_line()
    inline_chip()
    hip_hop_turntable()
    for p in sorted(OUT.glob('*.gif')):
        im=Image.open(p)
        print(f'{p.name}: {im.width}x{im.height}, {im.n_frames} frames, {p.stat().st_size:,} bytes')
