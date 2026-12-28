"""Generate the static terminal profile. Run with Pillow and pyfiglet installed."""
from pathlib import Path
from html import escape
import sys
from PIL import Image, ImageOps, ImageDraw, ImageFont
from pyfiglet import Figlet

ROOT = Path(__file__).parent
assets = ROOT / 'assets'
assets.mkdir(exist_ok=True)
photo = Image.open(sys.argv[1]).convert('RGB')
# Focus the ASCII portrait on the person in the supplied photograph.
portrait = ImageOps.autocontrast(photo.crop((205, 625, 705, 1156)).convert('L'))
portrait = portrait.resize((62, 44), Image.Resampling.LANCZOS)
ramp = ' .,:;irsXA253hMHGS#9B&@'
ascii_rows = [''.join(ramp[min(len(ramp)-1, int((portrait.getpixel((x,y))/255)**0.8*(len(ramp)-1)))] for x in range(62)) for y in range(44)]
W,H = 1200,650
bg,fg,blue,orange,muted,green = '#151b23','#dce7f3','#a5d6ff','#ffa657','#647487','#3fb950'
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">', '<title id="title">Vinayak Tiwari | Symmetry7 terminal profile</title>', '<desc id="desc">ASCII portrait from Vinayak’s photo alongside education, technical skills, experience, and contact details.</desc>',f'<rect width="{W}" height="{H}" rx="12" fill="{bg}"/>']
preview = Image.new('RGB',(W,H),bg)
draw = ImageDraw.Draw(preview)
fontpath = 'C:/Windows/Fonts/consola.ttf'
def text(x,y,s,color=fg,size=16):
    svg.append(f'<text x="{x}" y="{y}" fill="{color}" font-family="Consolas, Liberation Mono, monospace" font-size="{size}" xml:space="preserve">{escape(s)}</text>')
    draw.text((x,y),s,font=ImageFont.truetype(fontpath,size),fill=color,anchor='ls')
for i,line in enumerate(ascii_rows):
    text(22,32+i*12.4,line,blue,12)
text(22,603,'VINAYAK TIWARI',fg,16)
text(22,626,'AI / FULL STACK / COMPETITIVE PROGRAMMING',muted,12)
x=505
text(x,34,'Symmetry7@github',blue)
text(x,58,'---------------------------------------------------------------',muted)
rows = [
 ('Name','Vinayak Tiwari'),
 ('Host','KIIT, Bhubaneswar'),
 ('Kernel','B.Tech CSE (2024 - 2028)'),
 ('Editor','VS Code'),
 None,
 ('Languages','Python / C++ / C / JavaScript / TypeScript'),
 ('Web & APIs','React / Next.js / FastAPI / Supabase'),
 ('UI & schema','Tailwind CSS / Pydantic / Zod'),
 ('AI & LLMs','Azure OpenAI / Gemini API / LangChain'),
 ('Retrieval','RAG / Azure AI Search / Vector Embeddings'),
 ('Databases','PostgreSQL / MongoDB / Vector Databases'),
 ('Vision','PyTorch / YOLO11 / OpenCV / ByteTrack'),
 ('Deployment','Docker / Kubernetes / AWS / Azure / Vercel'),
 None,
 ('Experience','AI Engineering Intern @ InseLabs'),
 ('Community','Academic Associate & Web Developer, IIWCPC'),
 ('Focus','DSA / Generative AI / DevOps / OOP'),
 None,
 ('Email','vinayaktiwari732@gmail.com'),
 ('Portfolio','symmetry7.tech'),
 ('LinkedIn','in/vinayaktiwari9'),
 ('GitHub','github.com/Symmetry7'),
 None,
 ('Highlights','ICPC Amritapuri Regionalist / CF Specialist'),
]
for i,row in enumerate(rows):
    y=83+i*21.5
    if row:
        key,value=row
        text(x,y,'.',muted,14)
        text(x+18,y,key,orange,14)
        text(x+120,y,':',muted,14)
        text(x+137,y,value,blue,14)
text(x,625,'Symmetry7@github',green,16)
text(x+164,625,'~:$',fg,16)
svg.append(f'<rect x="{x+205}" y="611" width="10" height="18" fill="{green}"/>')
svg.append('</svg>')
(assets/'terminal-profile.svg').write_text('\n'.join(svg),encoding='utf-8')
preview.save(ROOT/'profile-preview.png')
banner = '\n'.join(line.rstrip() for line in Figlet(font='ansi_shadow',width=120).renderText('VINAYAK').rstrip().splitlines())
header = '```text\n' + '='*86+'\n'+banner+'\n'+'='*86+'\n[ SYSTEM STATUS: ONLINE ] [ NODE: VINAYAK-TIWARI ] [ SHELL: /bin/bash ]\n'+'='*86+'\n```\n\n'
header += '<img src="assets/terminal-profile.svg" width="100%" alt="Vinayak Tiwari — ASCII portrait, KIIT CSE 2024–2028, AI engineering, full-stack development, and competitive programming. Email: vinayaktiwari732@gmail.com." />\n\n'
readme = (ROOT/'README.md').read_text(encoding='utf-8')
start = readme.index('<table align="center">')
readme = header + '<div align="center">\n\n' + readme[start:]
start = readme.index('## `TECH-MATRIX`')
end = readme.index('## `TELEMETRY`',start)
skills = '''## `TECH-MATRIX`

| Stack | Technologies |
| --- | --- |
| Languages | Python, C++, C, JavaScript, TypeScript |
| AI & LLMs | Azure OpenAI, Gemini API, LangChain, RAG, prompt engineering, context windows |
| Retrieval & data | Azure AI Search, semantic search, vector embeddings, vector databases, PostgreSQL, MongoDB |
| Web & APIs | FastAPI, Pydantic, Zod, React, Next.js, Supabase, Tailwind CSS |
| Computer vision | PyTorch, YOLO11, OpenCV, ByteTrack, ONNX Runtime |
| Cloud & tools | Docker, Kubernetes, AWS, Azure, Vercel, Git, VS Code |
| Foundations | Data structures & algorithms, object-oriented programming, DevOps, generative AI |

'''
readme=readme[:start]+skills+readme[end:]
(ROOT/'README.md').write_text(readme,encoding='utf-8')
print('Generated terminal-profile.svg and updated README.md')
