# Builds assets/jcard-dark.svg and assets/jcard-light.svg: the cassette from adbhutkhatri.me's loader lying on its
# opened J-card. GitHub shows SVGs through <img>, so the fonts are subset to the glyphs used and embedded as data URIs.
import base64, io, pathlib
from fontTools.ttLib import TTFont
from fontTools.subset import Subsetter, Options

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = ROOT / 'tools' / 'fonts'

SIDE_A = [('A1', 'Pokemanion', 'terminal pet'), ('A2', 'Pokédex-02', 'ESP32-S3'),
          ('A3', 'Vinyl Radio', 'web'), ('A4', 'Gen-5 Sprite Lab', 'pixel art')]
SIDE_B = [('B1', 'Finder Lasso', 'macOS'), ('B2', 'Thomso 3D map', 'three.js'),
          ('B3', 'Sitelens', 'tooling'), ('B4', 'Campus Dashboard', 'IIT Roorkee')]
NAME = 'adbhut khatri'
SUB = 'software, hardware and pixel art, from IIT Roorkee'
FOOT_L, FOOT_R = 'adbhutkhatri.me', 'recorded 2024 to 2026'
SPINE = 'ADBHUT KHATRI'


def font_uri(file, text, fmt='woff2'):
    f = TTFont(FONTS / file)
    opts = Options(); opts.flavor = fmt; opts.layout_features = ['kern', 'liga']; opts.desubroutinize = True
    s = Subsetter(opts); s.populate(text=text); s.subset(f)
    f.flavor = fmt; buf = io.BytesIO(); f.save(buf)
    return f"data:font/{fmt};base64,{base64.b64encode(buf.getvalue()).decode()}"


def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;')


def tracks(x, y, rows, ink, mute):
    out = []
    for i, (n, t, tag) in enumerate(rows):
        yy = y + i * 25
        out.append(f'<text x="{x}" y="{yy}" class="r" font-size="12.5" fill="{mute}" letter-spacing="1">{n}</text>'
                   f'<text x="{x + 30}" y="{yy}" class="h" font-size="16" fill="{ink}">{esc(t)}</text>'
                   f'<text x="{x + 442}" y="{yy}" class="r" font-size="11.5" fill="{mute}" text-anchor="end" letter-spacing=".6">{esc(tag)}</text>'
                   f'<path d="M{x} {yy + 8.5}H{x + 442}" stroke="{mute}" stroke-opacity=".22" stroke-width=".6"/>')
    return ''.join(out)


def build(theme):
    dark = theme == 'dark'
    shadow = 'rgba(0,0,0,.7)' if dark else 'rgba(70,45,20,.28)'
    paper, paper2, ink, mute, red = '#f1ebdd', '#e5dcc8', '#1c1a19', '#6f6557', '#a8342c'
    marker_text = NAME
    ronz = ''.join(r[0] + r[2] for r in SIDE_A + SIDE_B) + SUB + FOOT_L + FOOT_R + SPINE + 'SIDE ABC·60'
    hed = ''.join(r[1] for r in SIDE_A + SIDE_B)
    css = f"""
@font-face{{font-family:M;src:url({font_uri('PermanentMarker.ttf', marker_text)})}}
@font-face{{font-family:R;src:url({font_uri('Ronzino-Regular.woff2', ronz)})}}
@font-face{{font-family:RB;src:url({font_uri('Ronzino-Bold.woff2', ronz)})}}
@font-face{{font-family:H;src:url({font_uri('HedvigLettersSerif-opsz.woff2', hed)})}}
.m{{font-family:M,'Permanent Marker',cursive}} .r{{font-family:R,sans-serif}} .b{{font-family:RB,sans-serif;font-weight:700}} .h{{font-family:H,Georgia,serif}}
.reel{{transform-box:fill-box;transform-origin:center;animation:spin 3.2s linear infinite}}
.pl{{transform-box:fill-box;transform-origin:center;animation:feed 48s ease-in-out infinite alternate}}
.pr{{transform-box:fill-box;transform-origin:center;animation:take 48s ease-in-out infinite alternate}}
@keyframes spin{{to{{transform:rotate(-360deg)}}}}
@keyframes feed{{from{{transform:scale(1)}}to{{transform:scale(.62)}}}}
@keyframes take{{from{{transform:scale(.62)}}to{{transform:scale(1)}}}}
@media (prefers-reduced-motion:reduce){{.reel,.pl,.pr{{animation:none}}}}
"""
    reel = lambda cx: (f'<g class="reel"><circle cx="{cx}" cy="109" r="13" fill="#ece6d8"/><circle cx="{cx}" cy="109" r="5.5" fill="#0b0b0d"/>'
                       f'<path d="M{cx} 96v6M{cx} 116v6M{cx-13} 109h6M{cx+7} 109h6" stroke="#0b0b0d" stroke-width="2.2" stroke-linecap="round"/></g>')
    cassette = f"""
<g transform="translate(30 184) rotate(-5 160 102) scale(1.3)">
  <rect x="3" y="3" width="314" height="198" rx="12" fill="url(#sh)" stroke="#34343a" stroke-width="1.5"/>
  <rect x="9" y="9" width="302" height="186" rx="8" fill="none" stroke="rgba(255,255,255,.04)"/>
  <rect x="22" y="18" width="276" height="122" rx="5" fill="url(#lb)"/>
  <rect x="22" y="18" width="276" height="17" rx="5" fill="{red}"/><rect x="22" y="29" width="276" height="6" fill="{red}"/>
  <text x="34" y="30.5" class="r" font-size="8.5" letter-spacing="2" fill="#f6e9dc">SIDE A</text>
  <text x="286" y="30.5" text-anchor="end" class="r" font-size="8.5" letter-spacing="1.5" fill="#f6e9dc">C·60</text>
  <path d="M38 62 H282 M38 76 H282" stroke="#cdbfa6" stroke-width=".8"/>
  <text class="m" x="44" y="72" font-size="15" fill="{ink}" transform="rotate(-1.2 160 66)">{NAME}</text>
  <rect x="80" y="82" width="160" height="54" rx="27" fill="#0b0b0d"/>
  <g clip-path="url(#win)">
    <rect x="84" y="86" width="152" height="46" fill="#121214"/>
    <circle class="pl" cx="118" cy="109" r="31" fill="url(#pk)"/>
    <circle class="pr" cx="202" cy="109" r="31" fill="url(#pk)"/>
  </g>
  {reel(118)}{reel(202)}
  <path d="M72 201 L86 160 H234 L248 201" fill="#1e1e22" stroke="#34343a" stroke-width="1.2"/>
  <circle cx="112" cy="182" r="5" fill="#0b0b0d"/><circle cx="208" cy="182" r="5" fill="#0b0b0d"/><rect x="146" y="176" width="28" height="12" rx="2" fill="#0b0b0d"/>
  <g fill="#4a4a52"><circle cx="16" cy="16" r="3"/><circle cx="304" cy="16" r="3"/><circle cx="16" cy="188" r="3"/><circle cx="304" cy="188" r="3"/><circle cx="160" cy="194" r="2.5"/></g>
</g>"""
    jx, jy, jw, jh = 398, 26, 536, 412          # the opened J-card: red spine strip, then the inside panel
    jcard = f"""
<g transform="rotate(1.6 {jx + jw / 2} {jy + jh / 2})" filter="url(#ds)">
  <rect x="{jx}" y="{jy}" width="{jw}" height="{jh}" rx="3" fill="url(#pp)"/>
  <rect x="{jx}" y="{jy}" width="{jw}" height="{jh}" rx="3" filter="url(#grain)" opacity=".5"/>
  <rect x="{jx}" y="{jy}" width="40" height="{jh}" fill="{red}"/>
  <path d="M{jx + 40} {jy}V{jy + jh}" stroke="#000" stroke-opacity=".18"/>
  <text transform="translate({jx + 25} {jy + 20}) rotate(-90)" text-anchor="end" class="b" font-size="11" letter-spacing="3" fill="#f6e9dc">{SPINE}</text>
  <text x="{jx + 70}" y="{jy + 62}" class="m" font-size="36" fill="{ink}" transform="rotate(-1.4 {jx + 200} {jy + 50})">{NAME}</text>
  <text x="{jx + 72}" y="{jy + 90}" class="r" font-size="12.5" fill="{mute}" letter-spacing=".4">{SUB}</text>
  <path d="M{jx + 70} {jy + 108}H{jx + jw - 24}" stroke="{ink}" stroke-width="1.2"/>
  <text x="{jx + 70}" y="{jy + 134}" class="b" font-size="10.5" letter-spacing="3" fill="{red}">SIDE A</text>
  {tracks(jx + 70, jy + 160, SIDE_A, ink, mute)}
  <text x="{jx + 70}" y="{jy + 272}" class="b" font-size="10.5" letter-spacing="3" fill="{red}">SIDE B</text>
  {tracks(jx + 70, jy + 298, SIDE_B, ink, mute)}
  <text x="{jx + 70}" y="{jy + jh - 14}" class="r" font-size="11" fill="{mute}" letter-spacing=".5">{FOOT_L}</text>
  <text x="{jx + jw - 24}" y="{jy + jh - 14}" class="r" font-size="11" fill="{mute}" text-anchor="end" letter-spacing=".5">{FOOT_R}</text>
</g>"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="960" height="480" viewBox="0 0 960 480" role="img" aria-label="A cassette labelled adbhut khatri on its open J-card. Side A: Pokemanion, Pokédex-02, Vinyl Radio, Gen-5 Sprite Lab. Side B: Finder Lasso, Thomso 3D map, Sitelens, Campus Dashboard.">
<style>{css}</style>
<defs>
  <linearGradient id="sh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#26262b"/><stop offset=".5" stop-color="#18181c"/><stop offset="1" stop-color="#101013"/></linearGradient>
  <linearGradient id="lb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1ebdd"/><stop offset="1" stop-color="#e3dac6"/></linearGradient>
  <linearGradient id="pp" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{paper}"/><stop offset="1" stop-color="{paper2}"/></linearGradient>
  <radialGradient id="pk" cx=".5" cy=".5" r=".5"><stop offset=".55" stop-color="#4a3424"/><stop offset=".97" stop-color="#2e2016"/><stop offset="1" stop-color="#5a4130"/></radialGradient>
  <clipPath id="win"><rect x="84" y="86" width="152" height="46" rx="23"/></clipPath>
  <filter id="ds" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="{shadow}"/></filter>
  <filter id="grain" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 .42  0 0 0 0 .36  0 0 0 0 .28  0 0 0 .35 0"/></filter>
</defs>
{jcard}
<g filter="url(#ds)">{cassette}</g>
</svg>"""


for t in ('dark', 'light'):
    p = ROOT / 'assets' / f'jcard-{t}.svg'
    p.write_text(build(t))
    print(p.name, p.stat().st_size // 1024, 'KB')
