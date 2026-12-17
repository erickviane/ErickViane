"""Ferramentas para gerar SVGs com fontes embutidas (só os caracteres usados) e imagens em data URI.

Usado pelo gerar.py. As fontes são variáveis: o subconjunto mantém os eixos (peso, largura).
"""
import base64
import html
import io
import re
from functools import lru_cache

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer


class Fonte:
    def __init__(self, familia, arquivo, peso="400", largura=None):
        self.familia, self.arquivo, self.peso, self.largura = familia, arquivo, peso, largura

    @lru_cache(maxsize=None)
    def _instancia(self, wght, wdth):
        f = TTFont(self.arquivo)
        if "fvar" in f:
            eixos = {a.axisTag: (a.minValue, a.defaultValue, a.maxValue) for a in f["fvar"].axes}
            alvo = {}
            if "wght" in eixos:
                alvo["wght"] = max(eixos["wght"][0], min(eixos["wght"][2], wght))
            if "wdth" in eixos:
                alvo["wdth"] = max(eixos["wdth"][0], min(eixos["wdth"][2], wdth))
            f = instancer.instantiateVariableFont(f, alvo)
        return f

    def largura_texto(self, texto, tamanho, wght=400, wdth=100, espacamento=0.0):
        """Largura do texto em px, pelas métricas reais da fonte no peso/largura pedidos."""
        f = self._instancia(wght, wdth)
        cmap, hmtx, upm = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
        total = 0
        for ch in texto:
            g = cmap.get(ord(ch)) or cmap.get(0x20)
            total += hmtx[g][0]
        return total * tamanho / upm + espacamento * tamanho * max(len(texto) - 1, 0)

    def face(self, caracteres):
        f = TTFont(self.arquivo)
        opcoes = subset.Options()
        opcoes.flavor = "woff2"
        opcoes.layout_features = ["*"]
        opcoes.name_IDs = ["*"]
        opcoes.notdef_outline = True
        sub = subset.Subsetter(opcoes)
        sub.populate(unicodes={ord(c) for c in caracteres} | {0x20})
        sub.subset(f)
        buf = io.BytesIO()
        f.flavor = "woff2"
        f.save(buf)
        dados = base64.b64encode(buf.getvalue()).decode()
        extra = f"font-weight:{self.peso};" + (f"font-stretch:{self.largura};" if self.largura else "")
        return f"@font-face{{font-family:'{self.familia}';src:url(data:font/woff2;base64,{dados}) format('woff2');{extra}}}"


def esc(t):
    return html.escape(t, quote=True)


def caracteres_de_texto(svg):
    sem_estilo = re.sub(r"<style>.*?</style>", "", svg, flags=re.S)
    textos = re.findall(r">([^<>]+)<", sem_estilo)
    return set(html.unescape("".join(textos)))


def embutir_fontes(svg, fontes):
    chars = caracteres_de_texto(svg)
    usadas = [f for f in fontes if f"'{f.familia}'" in svg or f'"{f.familia}"' in svg]
    css = "".join(f.face(chars) for f in usadas)
    return svg.replace("/*FONTES*/", css)


def imagem_data_uri(caminho, largura=None, qualidade=82, recorte=None, formato="WEBP"):
    from PIL import Image

    im = Image.open(caminho).convert("RGB")
    if recorte:
        im = im.crop(recorte)
    if largura and im.width > largura:
        im = im.resize((largura, round(im.height * largura / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, formato, quality=qualidade, method=6) if formato == "WEBP" else im.save(buf, formato, quality=qualidade)
    mime = "image/webp" if formato == "WEBP" else "image/jpeg"
    return f"data:{mime};base64,{base64.b64encode(buf.getvalue()).decode()}", im.size


def quebrar(fonte, texto, tamanho, maximo, wght=400, wdth=100):
    """Quebra o texto em linhas que cabem em `maximo` px."""
    linhas, atual = [], ""
    for palavra in texto.split():
        teste = (atual + " " + palavra).strip()
        if fonte.largura_texto(teste, tamanho, wght, wdth) <= maximo:
            atual = teste
        else:
            linhas.append(atual)
            atual = palavra
    if atual:
        linhas.append(atual)
    return linhas


MOVIMENTO_REDUZIDO = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
