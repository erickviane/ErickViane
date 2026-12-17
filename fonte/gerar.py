"""Gera as imagens animadas do perfil github.com/ErickViane em ../assets.

Uso: python fonte/gerar.py
Textos e números vêm do site erickviane.com (pasta ../../site-erick). Fontes: Space Grotesk e Inter, do mesmo site.
"""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from svgkit import MOVIMENTO_REDUZIDO, Fonte, embutir_fontes, esc, quebrar  # noqa: E402

RAIZ = AQUI.parent
SAIDA = RAIZ / "assets"
SITE = RAIZ.parent / "site-erick"
SG = Fonte("Space Grotesk", str(SITE / "fonts/space-grotesk-latin.woff2"), "300 700")
IN = Fonte("Inter", str(SITE / "fonts/inter-latin.woff2"), "100 900")
FONTES = [SG, IN]
MONO = "ui-monospace,'Cascadia Code','SF Mono',Menlo,Consolas,monospace"

BG, SUP, SUP2 = "#0b0b12", "#14141f", "#1b1b29"
TXT, TXT2, MUT = "#f4f4fa", "#b6b6c8", "#7e7e96"
A1, A2, A3 = "#6366f1", "#8b5cf6", "#ec4899"
G1, G2, G3 = "#818cf8", "#a78bfa", "#f472b6"
VERDE = "#34d399"

GRAD = f'<stop offset="0" stop-color="{G1}"/><stop offset=".45" stop-color="{G2}"/><stop offset="1" stop-color="{G3}"/>'


def mono_w(texto, tam):
    return round(len(texto) * tam * 0.6, 1)


def doc(w, h, corpo, css="", defs="", titulo="", desc=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t d">
<title id="t">{esc(titulo)}</title><desc id="d">{esc(desc)}</desc>
<defs><style>/*FONTES*/
.h{{font-family:'Space Grotesk',sans-serif}}.b{{font-family:'Inter',sans-serif}}.m{{font-family:{MONO}}}
{css}{MOVIMENTO_REDUZIDO}</style>
<linearGradient id="gr" x1="0" y1="0" x2="1" y2="1">{GRAD}</linearGradient>
<linearGradient id="borda" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{G1}" stop-opacity=".55"/><stop offset=".5" stop-color="#ffffff" stop-opacity=".06"/><stop offset="1" stop-color="{G3}" stop-opacity=".45"/></linearGradient>
<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>
{defs}</defs>
{corpo}</svg>"""


def cartao(w, h, rx=24, orbes=""):
    return f"""<clipPath id="cc"><rect width="{w}" height="{h}" rx="{rx}"/></clipPath>
<g clip-path="url(#cc)"><rect width="{w}" height="{h}" fill="{BG}"/>{orbes}</g>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{rx - .5}" fill="none" stroke="url(#borda)"/>"""


def salvar(nome, svg):
    SAIDA.mkdir(exist_ok=True)
    final = embutir_fontes(svg, FONTES)
    (SAIDA / nome).write_text(final, encoding="utf-8")
    print(f"  {nome}: {len(final) // 1024} KB")


def check(x, y, cor=VERDE):
    return f'<path d="M{x} {y}l4.5 4.5 8.5-9" fill="none" stroke="{cor}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'


# ---------------------------------------------------------------- capa
def capa():
    w, h = 1200, 560
    css = """
@keyframes d1{0%,100%{transform:translate(0,0)}50%{transform:translate(70px,40px)}}
@keyframes d2{0%,100%{transform:translate(0,0)}50%{transform:translate(-90px,-30px)}}
@keyframes d3{0%,100%{transform:translate(0,0)}50%{transform:translate(-40px,60px)}}
.o1{animation:d1 16s ease-in-out infinite}.o2{animation:d2 19s ease-in-out infinite}.o3{animation:d3 14s ease-in-out infinite}
@keyframes flutua{0%,100%{transform:translateY(0)}50%{transform:translateY(-9px)}}
.janela{animation:flutua 7s ease-in-out infinite}
@keyframes entra{from{opacity:0;transform:translateX(-8px)}to{opacity:1;transform:none}}
.ln{animation:entra .45s ease-out both}
@keyframes sobe{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}
.s{animation:sobe .8s cubic-bezier(.2,.7,.2,1) both}
@keyframes pisca{0%,49%{opacity:1}50%,100%{opacity:0}}
.cur{animation:pisca 1.05s steps(1) infinite}
"""
    orbes = f"""<g filter="url(#blur)">
<circle class="o1" cx="170" cy="110" r="190" fill="{A1}" opacity=".42"/>
<circle class="o2" cx="820" cy="500" r="230" fill="{A2}" opacity=".32"/>
<circle class="o3" cx="1090" cy="70" r="170" fill="{A3}" opacity=".26"/></g>
<rect width="{w}" height="{h}" fill="url(#grade)" mask="url(#mg)"/>"""
    defs = f"""<pattern id="grade" width="44" height="44" patternUnits="userSpaceOnUse"><path d="M44 0H0V44" fill="none" stroke="#fff" stroke-opacity=".055"/></pattern>
<radialGradient id="rg" cx=".32" cy=".42" r=".75"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient>
<mask id="mg"><rect width="{w}" height="{h}" fill="url(#rg)"/></mask>
<linearGradient id="nome" gradientUnits="userSpaceOnUse" x1="60" y1="0" x2="660" y2="0" spreadMethod="reflect">{GRAD}
<animateTransform attributeName="gradientTransform" type="translate" values="0 0;260 0;0 0" dur="9s" repeatCount="indefinite"/></linearGradient>"""

    # selo "trabalhando para o exterior"
    selo = "Trabalhando para o exterior há mais de 4 anos"
    sw = IN.largura_texto(selo, 14.5, 500) + 54
    selo_svg = f"""<g class="s" style="animation-delay:.05s">
<rect x="64" y="64" width="{sw:.0f}" height="36" rx="18" fill="#ffffff08" stroke="#ffffff1f"/>
<circle cx="85" cy="82" r="4" fill="{VERDE}"/><circle cx="85" cy="82" r="4" fill="none" stroke="{VERDE}" stroke-width="2">
<animate attributeName="r" values="4;12" dur="1.8s" repeatCount="indefinite"/><animate attributeName="opacity" values=".9;0" dur="1.8s" repeatCount="indefinite"/></circle>
<text x="101" y="87" class="b" font-size="14.5" font-weight="500" fill="{TXT2}">{esc(selo)}</text></g>"""

    nome = f"""<g class="s" style="animation-delay:.15s"><text x="60" y="200" class="h" font-size="94" font-weight="700" letter-spacing="-2.5" fill="url(#nome)">Erick Viane</text></g>
<g class="s" style="animation-delay:.3s"><text x="64" y="248" class="b" font-size="23" font-weight="500" fill="{TXT2}">Growth &amp; RevOps <tspan fill="{G2}">·</tspan> Desenvolvedor Full-Stack</text>
<rect x="64" y="282" width="120" height="3" rx="1.5" fill="url(#gr)"/></g>"""

    # terminal digitando, só com CSS: sem animação (movimento reduzido), o comando aparece inteiro
    cmd = "$ ship --growth --revops --ia"
    tam = 17
    total = mono_w(cmd, tam)
    n = len(cmd)
    dur = n * 0.055
    inicio = 1.0
    fim = inicio + dur
    css += f"""@keyframes digita{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
.tipo{{transform-box:fill-box;transform-origin:left;animation:digita {dur:.2f}s {inicio}s steps({n}) both}}
@keyframes anda{{from{{transform:translateX(-{total}px)}}to{{transform:none}}}}
.cur1{{animation:anda {dur:.2f}s {inicio}s steps({n}) both,pisca 1.05s steps(1) infinite}}"""
    terminal = f"""<clipPath id="tipo"><rect class="tipo" x="64" y="318" width="{total + 2}" height="30"/></clipPath>
<text x="64" y="340" class="m" font-size="{tam}" textLength="{total}" lengthAdjust="spacing" clip-path="url(#tipo)" fill="{TXT}"><tspan fill="{G3}">$</tspan> ship <tspan fill="{G1}">--growth</tspan> <tspan fill="{G1}">--revops</tspan> <tspan fill="{G1}">--ia</tspan></text>
<rect class="cur1" x="{64 + total + 3}" y="325" width="9" height="19" rx="1.5" fill="{G2}"/>
<g class="ln" style="animation-delay:{fim + .25:.2f}s">{check(66, 371)}<text x="92" y="378" class="m" font-size="16" fill="{TXT2}">máquinas de crescimento no ar</text></g>
<g class="ln" style="animation-delay:{fim + .6:.2f}s">{check(66, 403)}<text x="92" y="410" class="m" font-size="16" fill="{TXT2}">15+ anos · 50+ projetos · 10+ empresas</text></g>"""

    rodape = f"""<g class="s" style="animation-delay:.5s">
<circle cx="72" cy="489" r="8" fill="none" stroke="{G2}" stroke-width="1.6"/><path d="M64 489h16M72 481c-3.5 4-3.5 12 0 16M72 481c3.5 4 3.5 12 0 16" fill="none" stroke="{G2}" stroke-width="1.3"/>
<text x="90" y="495" class="m" font-size="16" fill="{G2}">erickviane.com</text>
<text x="246" y="495" class="b" font-size="15" fill="{MUT}">Belo Horizonte, Brasil · para o mundo</text></g>"""

    # janela de código
    K, V, P, S, N, F, C, PU = "#a78bfa", TXT, "#818cf8", "#f9a8d4", "#fcd34d", "#93c5fd", "#6b6b85", MUT
    linhas = [
        [("const", K), (" erick ", V), ("= {", PU)],
        [("  base", P), (": ", PU), ('"Belo Horizonte, BR"', S), (",", PU)],
        [("  foco", P), (": [", PU), ('"Growth"', S), (", ", PU), ('"RevOps"', S), (", ", PU), ('"Full-Stack"', S), ("],", PU)],
        [("  stack", P), (": [", PU), ('"HubSpot"', S), (", ", PU), ('"TypeScript"', S), (", ", PU), ('"Python"', S), ("],", PU)],
        [("  ia", P), (": [", PU), ('"Claude Code"', S), (", ", PU), ('"LLMs"', S), (", ", PU), ('"workflows"', S), ("],", PU)],
        [("  desde", P), (": ", PU), ("2010", N), (",", PU)],
        [("};", PU)],
        [],
        [("ship", F), ("(erick); ", PU), ("// escala receita", C)],
    ]
    jx, jy, jw, jh = 662, 92, 482, 372
    tc = 15
    corpo_cod = []
    for i, ln in enumerate(linhas):
        if not ln:
            continue
        txt = "".join(t for t, _ in ln)
        spans = "".join(f'<tspan fill="{c}">{esc(t)}</tspan>' for t, c in ln)
        y = jy + 84 + i * 30
        corpo_cod.append(
            f'<g class="ln" style="animation-delay:{.55 + i * .12:.2f}s"><text x="{jx + 26}" y="{y}" class="m" font-size="{tc}" textLength="{mono_w(txt, tc)}" lengthAdjust="spacing" xml:space="preserve">{spans}</text></g>'
        )
    ultima_y = jy + 84 + 8 * 30
    cursor2 = f'<rect class="cur" x="{jx + 26 + mono_w("ship(erick); // escala receita", tc) + 4}" y="{ultima_y - 13}" width="8" height="16" rx="1.5" fill="{G2}" opacity=".9"/>'
    janela = f"""<g class="s" style="animation-delay:.35s"><g class="janela">
<rect x="{jx}" y="{jy}" width="{jw}" height="{jh}" rx="18" fill="{SUP}" fill-opacity=".86" stroke="#ffffff1a"/>
<path d="M{jx} {jy + 48}h{jw}" stroke="#ffffff12"/>
<circle cx="{jx + 24}" cy="{jy + 24}" r="6" fill="#ff5f57"/><circle cx="{jx + 44}" cy="{jy + 24}" r="6" fill="#febc2e"/><circle cx="{jx + 64}" cy="{jy + 24}" r="6" fill="#28c840"/>
<text x="{jx + jw / 2}" y="{jy + 29}" text-anchor="middle" class="m" font-size="13" fill="{MUT}">erick.ts</text>
{''.join(corpo_cod)}{cursor2}</g></g>"""

    corpo = cartao(w, h, 28, orbes) + selo_svg + nome + terminal + rodape + janela
    salvar("capa.svg", doc(w, h, corpo, css, defs, "Erick Viane", "Especialista em Growth & RevOps e Desenvolvedor Full-Stack, de Belo Horizonte para o mundo."))


# ---------------------------------------------------------------- números
def numeros():
    w, h = 1200, 176
    dados = [("15+", "anos de", "experiência"), ("50+", "projetos", "entregues"), ("10+", "empresas", "atendidas"), ("4+", "anos trabalhando", "para o exterior")]
    css = "@keyframes sobe{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}.s{animation:sobe .7s cubic-bezier(.2,.7,.2,1) both}"
    cw, gap = 285, 20
    partes = []
    for i, (n, l1, l2) in enumerate(dados):
        x = i * (cw + gap)
        partes.append(f"""<g class="s" style="animation-delay:{.1 + i * .12:.2f}s">
<rect x="{x + .5}" y="8.5" width="{cw - 1}" height="159" rx="22" fill="{SUP}" stroke="#ffffff14"/>
<rect x="{x + 28}" y="9" width="64" height="2" fill="url(#gr)"/>
<text x="{x + cw - 26}" y="42" text-anchor="end" class="m" font-size="12" fill="{MUT}">0{i + 1}</text>
<text x="{x + 26}" y="92" class="h" font-size="58" font-weight="700" letter-spacing="-1.5" fill="url(#gr)">{n}</text>
<text x="{x + 28}" y="124" class="b" font-size="17.5" fill="{TXT2}">{esc(l1)}</text>
<text x="{x + 28}" y="148" class="b" font-size="17.5" fill="{TXT2}">{esc(l2)}</text></g>""")
    desc = "15+ anos de experiência, 50+ projetos entregues, 10+ empresas atendidas, 4+ anos trabalhando para o exterior."
    salvar("numeros.svg", doc(w, h, "".join(partes), css, titulo="Números", desc=desc))


# ---------------------------------------------------------------- cabeçalhos de seção
SECOES = [
    ("01", "Sobre mim", "Crescimento na interseção entre", "tecnologia e estratégia"),
    ("02", "Trajetória", "Jornada", "profissional"),
    ("03", "Expertise", "Tecnologias e", "habilidades"),
    ("04", "Capacidades", "Do funil", "ao código"),
    ("05", "Depoimentos", "O que dizem sobre", "o trabalho"),
    ("06", "Contato", "Vamos construir algo que", "escala"),
]


def secoes():
    w, h = 1200, 118
    css = """@keyframes linha{from{transform:scaleX(0)}to{transform:scaleX(1)}}.l{transform-box:fill-box;transform-origin:left;animation:linha 1.1s .2s cubic-bezier(.2,.7,.2,1) both}
@keyframes sobe{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}.s{animation:sobe .7s cubic-bezier(.2,.7,.2,1) both}"""
    for num, rotulo, t1, t2 in SECOES:
        orbe = f'<g filter="url(#blur)"><circle cx="60" cy="60" r="110" fill="{A1}" opacity=".35"/><circle cx="1150" cy="110" r="120" fill="{A3}" opacity=".18"/></g>'
        tam = 38
        l1 = SG.largura_texto(t1 + " ", tam, 600) - 0.8 * (len(t1) + 1)
        corpo = cartao(w, h, 22, orbe) + f"""
<g class="s"><text x="40" y="44" class="m" font-size="14" fill="url(#gr)" font-weight="700">{num}</text>
<rect class="l" x="70" y="38.5" width="70" height="2" rx="1" fill="url(#gr)"/>
<text x="156" y="44" class="m" font-size="14" letter-spacing="2" fill="{TXT2}">{esc(rotulo.upper())}</text></g>
<g class="s" style="animation-delay:.15s"><text x="40" y="92" class="h" font-size="{tam}" font-weight="600" letter-spacing="-.8" fill="{TXT}">{esc(t1)} <tspan fill="url(#gr2)">{esc(t2)}</tspan></text></g>"""
        defs = f'<linearGradient id="gr2" gradientUnits="userSpaceOnUse" x1="{40 + l1:.0f}" y1="0" x2="{40 + l1 + SG.largura_texto(t2, tam, 600):.0f}" y2="0">{GRAD}</linearGradient>'
        salvar(f"secao-{num}.svg", doc(w, h, corpo, css, defs, f"{num} · {rotulo}", f"{t1} {t2}"))


# ---------------------------------------------------------------- trajetória
TRAJETORIA = [
    ("2010", "Suporte de TI", "CEMIG"),
    ("2012", "Estágio", "Planetário UFMG"),
    ("2014–2021", "Fundador & Lead Developer", "OctoPlus"),
    ("2022", "Desenvolvedor Full-Stack", "Banco Inter"),
    ("2022–2024", "Especialista em Growth", "XP Inc"),
    ("2024 → hoje", "Growth & RevOps", "D4U Immigration"),
    ("2025", "Consultor de Growth", "IOASYS & SCN Brasil"),
]


def trajetoria():
    w, h = 1200, 404
    y0, x0, x1 = 202, 140, 1060
    passo = (x1 - x0) / (len(TRAJETORIA) - 1)
    comp = x1 - x0 + 60
    css = f"""@keyframes risca{{from{{stroke-dashoffset:{comp}}}to{{stroke-dashoffset:0}}}}.linha{{stroke-dasharray:{comp};animation:risca 2.6s .2s cubic-bezier(.4,0,.2,1) both}}
@keyframes surge{{from{{opacity:0;transform:scale(.4)}}to{{opacity:1;transform:none}}}}.no{{transform-box:fill-box;transform-origin:center;animation:surge .5s cubic-bezier(.2,.9,.3,1.3) both}}
@keyframes sobe{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}.t{{animation:sobe .6s ease-out both}}"""
    orbe = f'<g filter="url(#blur)"><circle cx="300" cy="200" r="160" fill="{A1}" opacity=".2"/><circle cx="950" cy="200" r="170" fill="{A3}" opacity=".16"/></g>'
    partes = [f'<path class="linha" d="M{x0 - 30} {y0}H{x1 + 30}" stroke="url(#gl)" stroke-width="2.5" stroke-linecap="round" fill="none"/>']
    for i, (ano, papel, onde) in enumerate(TRAJETORIA):
        x = x0 + i * passo
        atraso = .35 + i * .3
        atual = "hoje" in ano
        cima = i % 2 == 0
        if cima:
            ya, yp, yo, l1, l2 = 90, 122, 148, 162, y0 - 12
        else:
            ya, yp, yo, l1, l2 = 270, 302, 328, y0 + 12, 248
        anel = ""
        if atual:
            anel = f'<circle cx="{x}" cy="{y0}" r="9" fill="none" stroke="{VERDE}" stroke-width="2"><animate attributeName="r" values="9;22" dur="2s" repeatCount="indefinite"/><animate attributeName="opacity" values=".8;0" dur="2s" repeatCount="indefinite"/></circle>'
        cor_no = VERDE if atual else G2
        partes.append(f"""<g class="no" style="animation-delay:{atraso:.2f}s"><circle cx="{x}" cy="{y0}" r="{11 if atual else 9}" fill="{BG}" stroke="{cor_no}" stroke-width="2.5"/><circle cx="{x}" cy="{y0}" r="{4.5 if atual else 3.5}" fill="{cor_no}"/></g>{anel}
<g class="t" style="animation-delay:{atraso + .15:.2f}s"><path d="M{x} {l1}V{l2}" stroke="#ffffff24" stroke-dasharray="3 4"/>
<text x="{x}" y="{ya}" text-anchor="middle" class="m" font-size="15.5" font-weight="700" fill="{VERDE if atual else G2}">{esc(ano)}</text>
<text x="{x}" y="{yp}" text-anchor="middle" class="h" font-size="20" font-weight="600" fill="{TXT}">{esc(papel)}</text>
<text x="{x}" y="{yo}" text-anchor="middle" class="b" font-size="16" fill="{TXT2}">{esc(onde)}</text></g>""")
        for t, tam, wg, f in ((papel, 20, 600, SG), (onde, 16, 400, IN)):
            larg = f.largura_texto(t, tam, wg)
            if larg > passo * 2 - 16:
                print(f"    aviso: '{t}' com {larg:.0f}px pode encostar no vizinho")
    partes.append(f'<text x="{w / 2}" y="382" text-anchor="middle" class="b" font-size="15.5" fill="{MUT}">15+ anos entre TI, desenvolvimento full-stack, produto e growth</text>')
    defs = f'<linearGradient id="gl" gradientUnits="userSpaceOnUse" x1="{x0}" y1="0" x2="{x1}" y2="0">{GRAD}</linearGradient>'
    corpo = cartao(w, h, 24, orbe) + "".join(partes)
    desc = "; ".join(f"{a}: {p}, {o}" for a, p, o in TRAJETORIA)
    salvar("trajetoria.svg", doc(w, h, corpo, css, defs, "Trajetória", desc))


# ---------------------------------------------------------------- stack
STACK = [
    ("Growth & RevOps", "grafico", ["HubSpot", "RevOps", "Estratégia de growth", "Automação de marketing", "ActiveCampaign", "SEO & conteúdo", "BI & dashboards"]),
    ("Desenvolvimento", "codigo", ["JavaScript / TypeScript", "React", "Node.js", "Python", "PHP", "APIs & integrações"]),
    ("WordPress & CMS", "camadas", ["Temas e plugins sob medida", "Sites e landing pages", "Performance e SEO técnico", "Integrações HubSpot e APIs", "Migrações e manutenção"]),
    ("IA & Produtividade", "brilho", ["Programação com IA", "Prompt engineering", "Integração com LLMs", "Automação de workflows", "Claude Code · Cursor"]),
]


def icone(tipo, x, y):
    s = f'fill="none" stroke="url(#gr)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
    if tipo == "grafico":
        return f'<path d="M{x} {y + 20}l7-8 6 5 9-12" {s}/><path d="M{x + 16} {y + 5}h6v6" {s}/>'
    if tipo == "codigo":
        return f'<path d="M{x + 7} {y + 4}l-7 8 7 8M{x + 19} {y + 4}l7 8-7 8M{x + 15} {y + 1}l-4 22" {s}/>'
    if tipo == "camadas":
        return f'<path d="M{x + 13} {y}l13 6.5-13 6.5-13-6.5z" {s}/><path d="M{x} {y + 12.5}l13 6.5 13-6.5" {s}/><path d="M{x} {y + 18.5}l13 6.5 13-6.5" {s}/>'
    return f'<path d="M{x + 12} {y}c1.6 6.4 4.6 9.4 11 11-6.4 1.6-9.4 4.6-11 11-1.6-6.4-4.6-9.4-11-11 6.4-1.6 9.4-4.6 11-11z" {s}/><path d="M{x + 25} {y + 15}l1 3 3 1-3 1-1 3-1-3-3-1 3-1z" {s}/>'


def stack():
    w, h = 1200, 424
    css = "@keyframes sobe{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}.s{animation:sobe .7s cubic-bezier(.2,.7,.2,1) both}"
    orbe = f'<g filter="url(#blur)"><circle cx="150" cy="350" r="170" fill="{A1}" opacity=".22"/><circle cx="1080" cy="40" r="160" fill="{A3}" opacity=".16"/></g>'
    cw, gap, x0 = 279, 14, 21
    partes = []
    for i, (titulo, ic, itens) in enumerate(STACK):
        x = x0 + i * (cw + gap)
        linhas = "".join(
            f'<rect x="{x + 26}" y="{114 + j * 37 - 6}" width="6" height="6" rx="1.5" fill="url(#gr)" opacity=".85"/><text x="{x + 42}" y="{114 + j * 37}" class="b" font-size="16.5" fill="{TXT2}">{esc(t)}</text>'
            for j, t in enumerate(itens)
        )
        for t in itens:
            if IN.largura_texto(t, 16.5) > cw - 58:
                print(f"    aviso: '{t}' não cabe no cartão")
        partes.append(f"""<g class="s" style="animation-delay:{.1 + i * .12:.2f}s">
<rect x="{x + .5}" y="24.5" width="{cw - 1}" height="375" rx="20" fill="{SUP}" fill-opacity=".9" stroke="#ffffff14"/>
{icone(ic, x + 24, 48)}<text x="{x + 64}" y="69" class="h" font-size="21" font-weight="600" fill="{TXT}">{esc(titulo)}</text>
<path d="M{x + 24} 88h{cw - 48}" stroke="#ffffff10"/>{linhas}</g>""")
    corpo = cartao(w, h, 24, orbe) + "".join(partes)
    desc = " | ".join(f"{t}: {', '.join(i)}" for t, _, i in STACK)
    salvar("stack.svg", doc(w, h, corpo, css, titulo="Tecnologias e habilidades", desc=desc))


# ---------------------------------------------------------------- capacidades (sem citar projetos)
CAPACIDADES = [
    ("revops", "RevOps · CRM", "Receita como sistema", "Arquitetura de CRM no HubSpot, pipelines, automações de marketing e vendas e dados de receita integrados de ponta a ponta, do primeiro clique ao contrato.", ["HubSpot", "RevOps", "CRM"]),
    ("growth", "Growth · Experimentação", "Growth orientado a dados", "Aquisição, funil e experimentação: hipótese, teste e ajuste depois do lançamento, com eventos e métricas de funil instrumentados no próprio produto.", ["Funil", "Experimentos", "Analytics"]),
    ("lifecycle", "Lifecycle · Automação", "Jornadas que convertem", "Automação de marketing de ciclo de vida: segmentação, jornadas, nutrição e reativação, com e-mail integrado ao CRM e ao produto.", ["ActiveCampaign", "Lifecycle", "E-mail"]),
    ("seo", "SEO · Conteúdo", "Achado por gente e por IA", "SEO técnico e de conteúdo, esteira de publicação, dados estruturados e mapas do site, mais um resumo em llms.txt para os assistentes de IA também entenderem.", ["SEO", "Conteúdo", "llms.txt"]),
    ("saas", "Produto · Full-stack", "SaaS de ponta a ponta", "Do problema à produção, sozinho: multi-tenant, papéis e permissões, filas, painel administrativo e onboarding. Arquitetura que aguenta crescer sem reescrever.", ["TypeScript", "Next.js", "Prisma"]),
    ("ia", "IA · LLMs · Agentes", "IA aplicada e agentes", "LLMs em produção: análise de documentos, assistentes com persona, triagem e resumo automáticos. E times de agentes orquestrados, com revisão antes de entrar no código.", ["Claude", "Gemini", "Agentes"]),
    ("backend", "Back-end · APIs", "APIs que aguentam o tranco", "APIs em Node e Python com tipagem de ponta a ponta, filas e jobs em segundo plano, cache em Redis e migrações versionadas. Assíncrono onde importa.", ["FastAPI", "NestJS", "BullMQ"]),
    ("dados", "Dados · BI · ETL", "Dados que viram decisão", "Extração de ERPs e sistemas legados, modelagem em PostgreSQL, dashboards para o dia a dia e coletores de dados públicos com cache e geocodificação.", ["PostgreSQL", "ETL", "Dashboards"]),
    ("legado", "Arquitetura", "Modernização de legado", "Reescrita de sistemas antigos sem parar a operação: testes de contrato contra o comportamento atual, migração incremental e paridade provada antes da troca.", ["Contratos", "Python", "Docker"]),
    ("infra", "DevOps · Operação", "Infra, deploy e operação", "Servidores Linux com Docker, nginx e TLS automático, monitoramento, backups com teste de restauração e deploy que confere, arquivo por arquivo, o que subiu.", ["Docker", "nginx", "Linux"]),
    ("seguranca", "Segurança · Privacidade", "Segurança desde o início", "Segredos fora do código, conteúdo cifrado com AES-256-GCM, CSP, sites sem rastreadores e uma trava que barra o deploy se algo confidencial vazar.", ["AES-256-GCM", "CSP", "Privacidade"]),
    ("qualidade", "QA · Testes", "Qualidade automatizada", "Testes de unidade e ponta a ponta, regressão visual pixel a pixel, acessibilidade verificada por máquina e testes de contrato de API antes de cada entrega.", ["Vitest", "Playwright", "axe-core"]),
    ("integracoes", "Integrações · Pagamentos", "Integrações e pagamentos", "Stripe com webhooks, APIs bancárias com certificado mTLS, bureaus de crédito, CRMs, bots no Telegram e e-mail transacional, tudo conversando.", ["Stripe", "Webhooks", "mTLS"]),
    ("telas", "Web · Mobile · Desktop", "Rápido em qualquer tela", "PWAs que funcionam offline, 3D com WebGL, imagens em AVIF e WebP e SEO técnico. E o mesmo produto levado a Android e desktop com React Native, Capacitor e Electron.", ["PWA", "WebGL", "Electron"]),
]


def capacidades():
    w = 590
    todas = [quebrar(IN, c[3], 18, w - 64) for c in CAPACIDADES]
    h = 148 + (max(len(l) for l in todas) - 1) * 28 + 96
    for i, (arq, tag, titulo, texto, chips) in enumerate(CAPACIDADES):
        link = None
        css = "@keyframes sobe{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}.s{animation:sobe .7s cubic-bezier(.2,.7,.2,1) both}"
        defs = f"""<linearGradient id="gb" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{w}" y2="{h}">{GRAD}
<animateTransform attributeName="gradientTransform" type="rotate" values="0 {w / 2} {h / 2};360 {w / 2} {h / 2}" dur="12s" repeatCount="indefinite"/></linearGradient>"""
        orbe = f'<g filter="url(#blur)"><circle cx="{520 if i % 2 else 60}" cy="40" r="130" fill="{A2 if i % 2 else A1}" opacity=".28"/></g>'
        tw = IN.largura_texto(tag.upper(), 12.5, 600, espacamento=.08) + 30
        linhas = todas[i]
        if SG.largura_texto(titulo, 30, 600) > w - 64:
            print(f"    aviso: título '{titulo}' não cabe")
        desc_svg = "".join(f'<text x="32" y="{150 + j * 28}" class="b" font-size="18" fill="{TXT2}">{esc(l)}</text>' for j, l in enumerate(linhas))
        cx, chips_svg = 32, []
        for c in chips:
            cwid = mono_w(c, 14) + 26
            chips_svg.append(f'<rect x="{cx}" y="{h - 64}" width="{cwid}" height="32" rx="16" fill="#ffffff08" stroke="#ffffff1c"/><text x="{cx + 13}" y="{h - 43}" class="m" font-size="14" fill="{TXT2}">{esc(c)}</text>')
            cx += cwid + 10
        seta = ""
        if link:
            seta = f'<text x="{w - 32}" y="{h - 39}" text-anchor="end" class="m" font-size="13" fill="{G2}">{esc(link)} ↗</text>'
        corpo = f"""<clipPath id="cc"><rect width="{w}" height="{h}" rx="22"/></clipPath>
<g clip-path="url(#cc)"><rect width="{w}" height="{h}" fill="{BG}"/>{orbe}</g>
<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="21.25" fill="none" stroke="url(#gb)" stroke-opacity=".55" stroke-width="1.5"/>
<g class="s"><rect x="32" y="30" width="{tw:.0f}" height="30" rx="15" fill="{A1}" fill-opacity=".14" stroke="{G1}" stroke-opacity=".35"/>
<text x="47" y="50" class="b" font-size="12.5" font-weight="600" letter-spacing=".9" fill="{G1}">{esc(tag.upper())}</text>
<text x="32" y="110" class="h" font-size="30" font-weight="600" letter-spacing="-.5" fill="{TXT}">{esc(titulo)}</text></g>
<g class="s" style="animation-delay:.12s">{desc_svg}{''.join(chips_svg)}{seta}</g>"""
        if cx - 8 > w - 64:
            print(f"    aviso: chips de '{titulo}' passam da borda")
        salvar(f"capacidade-{arq}.svg", doc(w, h, corpo, css, defs, titulo, f"{tag}. {texto}"))


# ---------------------------------------------------------------- botões
def botoes():
    css = "@keyframes brilho{0%{transform:translateX(0) skewX(-20deg)}60%,100%{transform:translateX(560px) skewX(-20deg)}}.br{animation:brilho 3.6s 1s ease-in-out infinite}"
    # site
    t = "erickviane.com"
    w = IN.largura_texto(t, 19, 600) + 112
    h = 62
    defs = f'<linearGradient id="gbt" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{A1}"/><stop offset="1" stop-color="{A2}"/></linearGradient><clipPath id="cb"><rect width="{w}" height="{h}" rx="31"/></clipPath>'
    corpo = f"""<g clip-path="url(#cb)"><rect width="{w}" height="{h}" fill="url(#gbt)"/><rect class="br" x="-120" y="-10" width="60" height="{h + 20}" fill="#fff" opacity=".22"/></g>
<circle cx="36" cy="31" r="9" fill="none" stroke="#fff" stroke-width="1.8"/><path d="M27 31h18M36 22c-4 4.5-4 13.5 0 18M36 22c4 4.5 4 13.5 0 18" fill="none" stroke="#fff" stroke-width="1.4"/>
<text x="58" y="38" class="b" font-size="19" font-weight="600" fill="#fff">{t}</text>
<path d="M{w - 40} 37l10-10M{w - 38} 27h8v8" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>"""
    salvar("botao-site.svg", doc(round(w), h, corpo, css, defs, "erickviane.com", "Abrir o site erickviane.com"))

    def escuro(nome, texto, icone_svg, titulo):
        w = IN.largura_texto(texto, 18, 500) + 86
        corpo = f"""<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="30.25" fill="{SUP}" stroke="url(#borda)" stroke-width="1.5"/>
{icone_svg}<text x="62" y="37.5" class="b" font-size="18" font-weight="500" fill="{TXT}">{esc(texto)}</text>"""
        salvar(nome, doc(round(w), h, corpo, titulo=titulo, desc=titulo))

    linkedin = f'<rect x="24" y="19" width="24" height="24" rx="5" fill="{G1}"/><text x="36" y="37" text-anchor="middle" class="b" font-size="15" font-weight="700" fill="{BG}">in</text>'
    escuro("botao-linkedin.svg", "LinkedIn", linkedin, "Perfil no LinkedIn")
    email = f'<rect x="24" y="21" width="26" height="20" rx="4" fill="none" stroke="{G2}" stroke-width="2"/><path d="M25 23l12 9 12-9" fill="none" stroke="{G2}" stroke-width="2" stroke-linejoin="round"/>'
    escuro("botao-email.svg", "contato@erickviane.com", email, "Enviar e-mail para contato@erickviane.com")


# ---------------------------------------------------------------- rodapé
def rodape():
    w, h = 1200, 170
    css = """@keyframes onda{from{transform:translateX(0)}to{transform:translateX(-400px)}}.w1{animation:onda 9s linear infinite}.w2{animation:onda 13s linear infinite}.w3{animation:onda 17s linear infinite}"""

    def onda(y, amp, cor, op, classe):
        d = f"M0 {y}" + "".join(f" q100 {-amp} 200 0 t200 0" for _ in range(4))
        return f'<path class="{classe}" d="{d}" fill="none" stroke="{cor}" stroke-width="1.6" stroke-opacity="{op}"/>'

    ondas = onda(118, 22, G1, .55, "w1") + onda(126, 16, G2, .45, "w2") + onda(132, 26, G3, .35, "w3")
    ondas = f'<g transform="translate(0 0)">{ondas}</g>'
    orbe = f'<g filter="url(#blur)"><circle cx="600" cy="170" r="200" fill="{A2}" opacity=".25"/></g>'
    corpo = cartao(w, h, 24, orbe + ondas) + f"""
<text x="{w / 2}" y="62" text-anchor="middle" class="h" font-size="24" font-weight="500" fill="{TXT}">Growth com código e IA, <tspan fill="url(#gr)">de Belo Horizonte para o mundo.</tspan></text>
<text x="{w / 2}" y="92" text-anchor="middle" class="m" font-size="14" fill="{MUT}">erickviane.com</text>"""
    salvar("rodape.svg", doc(w, h, corpo, css, titulo="Growth com código e IA", desc="Growth com código e IA, de Belo Horizonte para o mundo."))


# ---------------------------------------------------------------- README
DEPOIMENTOS = [
    ("Erick demonstrou habilidade em integrar tecnologia às estratégias de crescimento da empresa, apresentando soluções que atendiam às necessidades imediatas e contribuíam para os objetivos a longo prazo.", "Túlio Vieira", "CTO, XP Educação"),
    ("O Erick é, com certeza, um dos profissionais mais competentes com que eu já tive o prazer de trabalhar. Proativo, criativo, inovador e dedicado 100% em tudo que se propõe a fazer.", "Januacoelli França", "Estratégia de Marketing & Inbound"),
]


def readme():
    def sec(num):
        n, rot, t1, t2 = next(s for s in SECOES if s[0] == num)
        return f'<img src="assets/secao-{n}.svg" width="100%" alt="{esc(n)} · {esc(rot)}: {esc(t1)} {esc(t2)}">'

    pares = []
    for i in range(0, len(CAPACIDADES), 2):
        par = CAPACIDADES[i:i + 2]
        imgs = "&nbsp;\n  ".join(f'<img src="assets/capacidade-{c[0]}.svg" width="49%" alt="{esc(c[2])}: {esc(c[3])}">' for c in par)
        pares.append(f"<p>\n  {imgs}\n</p>")
    trajeto = "; ".join(f"{a}: {p}, {o}" for a, p, o in TRAJETORIA)
    stack_alt = " | ".join(f"{t}: {', '.join(i)}" for t, _, i in STACK)
    depo = "\n\n".join(f"> {t}\n>\n> **{n}** · {c}" for t, n, c in DEPOIMENTOS)
    md = f"""<a href="https://erickviane.com"><img src="assets/capa.svg" width="100%" alt="Erick Viane: Especialista em Growth &amp; RevOps e Desenvolvedor Full-Stack. Trabalhando para o exterior há mais de 4 anos."></a>

<img src="assets/numeros.svg" width="100%" alt="15+ anos de experiência, 50+ projetos entregues, 10+ empresas atendidas, 4+ anos trabalhando para o exterior">

{sec("01")}

Sou **especialista em Growth e RevOps** e **desenvolvedor full-stack**, de Belo Horizonte para o mundo. Ajudo empresas a desenhar e operar os sistemas que transformam marketing, vendas e produto em receita mensurável, e escrevo o código que faz isso rodar.

São mais de 15 anos entre TI, desenvolvimento full-stack, coordenação de produto e growth engineering. Há mais de 4 anos trabalho remotamente para o exterior, conduzindo growth e revenue operations para um time e um mercado globais.

```console
$ whoami
erick · growth & revops · full-stack · belo horizonte → mundo

$ cat foco.txt
growth strategy    aquisição, funil e experimentação orientados a dados
revops & hubspot   arquitetura de crm, automações e dados de receita
full-stack & wp    de sites sob medida a SaaS completos, do banco ao deploy
workflows com ia   agentes, llms e automações que tiram o trabalho repetido do time

$ cat principios.txt
→ primeiro o problema e quem paga por ele; a tela vem depois
→ segredo não mora no código
→ nada vai para produção sem teste, e o deploy confere o que subiu
→ agentes de ia no time: um orquestra e revisa, os outros executam
```

{sec("02")}

<img src="assets/trajetoria.svg" width="100%" alt="{esc(trajeto)}">

{sec("03")}

<img src="assets/stack.svg" width="100%" alt="{esc(stack_alt)}">

{sec("04")}

{chr(10).join(pares)}

{sec("05")}

{depo}

{sec("06")}

Tem um desafio de growth, RevOps ou produto em mente? Vamos conversar sobre como transformar isso num sistema que move receita de verdade.

<p align="center">
  <a href="https://erickviane.com"><img src="assets/botao-site.svg" height="52" alt="erickviane.com"></a>&nbsp;
  <a href="https://br.linkedin.com/in/erickviane"><img src="assets/botao-linkedin.svg" height="52" alt="LinkedIn"></a>&nbsp;
  <a href="mailto:contato@erickviane.com"><img src="assets/botao-email.svg" height="52" alt="contato@erickviane.com"></a>
</p>

<a href="https://erickviane.com"><img src="assets/rodape.svg" width="100%" alt="Growth com código e IA, de Belo Horizonte para o mundo. erickviane.com"></a>
"""
    (RAIZ / "README.md").write_text(md, encoding="utf-8")
    print("  README.md")


if __name__ == "__main__":
    capa()
    numeros()
    secoes()
    trajetoria()
    stack()
    capacidades()
    botoes()
    rodape()
    readme()
