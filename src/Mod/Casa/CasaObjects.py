# SPDX-License-Identifier: LGPL-2.1-or-later
# TD Tech — Bancada Casa (by TD Labs, baseado no FreeCAD)
"""Objetos paramétricos da Bancada Casa.

Cada peça é um ``Part::FeaturePython`` com propriedades em português
(Largura, Altura, Profundidade, Cor...) em milímetros. A geometria é
gerada com sólidos simples do Part (caixas, cilindros, prismas), então
mudar uma propriedade e recomputar atualiza a peça.

Convenção de eixos: X = largura (esquerda-direita da fachada),
Y = profundidade (frente da casa voltada para -Y), Z = altura.
A origem de cada peça fica no centro da base (x/y centrados, z=0 no chão),
para facilitar mover e girar com as ferramentas normais do programa.
"""

import os

import FreeCAD
import Part

__title__ = "TD Tech - Bancada Casa - objetos"
__author__ = "TD Labs"

# ---------------------------------------------------------------------------
# Utilidades de geometria
# ---------------------------------------------------------------------------


def _box(x, y, z, dx, dy, dz):
    """Caixa com canto mínimo em (x, y, z) e dimensões (dx, dy, dz)."""
    return Part.makeBox(dx, dy, dz, FreeCAD.Vector(x, y, z))


def _caixa_centrada(largura, profundidade, altura, z=0.0):
    return _box(-largura / 2.0, -profundidade / 2.0, z, largura, profundidade, altura)


def _cilindro_y(raio, profundidade, centro_z):
    """Cilindro com eixo em Y (para janela redonda na fachada)."""
    return Part.makeCylinder(
        raio, profundidade, FreeCAD.Vector(0, -profundidade / 2.0, centro_z),
        FreeCAD.Vector(0, 1, 0),
    )


def _prisma_x(pontos_yz, largura):
    """Extrude um perfil no plano YZ ao longo de X, centrado em X."""
    vetores = [FreeCAD.Vector(-largura / 2.0, y, z) for (y, z) in pontos_yz]
    vetores.append(vetores[0])
    face = Part.Face(Part.makePolygon(vetores))
    return face.extrude(FreeCAD.Vector(largura, 0, 0))


def _composto(partes):
    partes = [p for p in partes if p is not None]
    if len(partes) == 1:
        return partes[0]
    return Part.makeCompound(partes)


def _moldura(largura, altura, profundidade, espessura):
    """Quatro barras formando a moldura de porta/janela/vidro."""
    x0, y0 = -largura / 2.0, -profundidade / 2.0
    return [
        _box(x0, y0, 0, espessura, profundidade, altura),
        _box(x0 + largura - espessura, y0, 0, espessura, profundidade, altura),
        _box(x0, y0, 0, largura, profundidade, espessura),
        _box(x0, y0, altura - espessura, largura, profundidade, espessura),
    ]


# ---------------------------------------------------------------------------
# Base comum das peças
# ---------------------------------------------------------------------------


class PecaCasa:
    """Base das peças: propriedades comuns e reconstrução no execute()."""

    # (nome, tipo, padrão, descrição) — preenchido por cada peça
    PROPRIEDADES = []
    COR_PADRAO = (0.85, 0.85, 0.85)
    TRANSPARENCIA_PADRAO = 0

    def __init__(self, obj):
        for nome, tipo, padrao, descricao in self.PROPRIEDADES:
            if nome not in obj.PropertiesList:
                obj.addProperty(tipo, nome, "Casa", descricao, locked=True)
                setattr(obj, nome, padrao)
        if "Cor" not in obj.PropertiesList:
            obj.addProperty(
                "App::PropertyColor", "Cor", "Casa",
                "Cor da peça", locked=True,
            ).Cor = self.COR_PADRAO
        if "Transparencia" not in obj.PropertiesList:
            obj.addProperty(
                "App::PropertyPercent", "Transparencia", "Casa",
                "Transparência da peça (0 = opaca, 100 = invisível)",
                locked=True,
            ).Transparencia = self.TRANSPARENCIA_PADRAO
        obj.Proxy = self

    def construir(self, obj):
        raise NotImplementedError

    def execute(self, obj):
        obj.Shape = self.construir(obj)
        return None

    def onChanged(self, obj, prop):
        # A cor é aplicada pelo ViewProvider; aqui só garantimos recomputar
        # quando uma medida muda (o FreeCAD já marca o objeto como tocado).
        return None

    def dumps(self):
        return None

    def loads(self, state):
        return None


def _dimensoes(largura, altura, profundidade):
    return [
        ("Largura", "App::PropertyLength", float(largura), "Largura da peça (mm)"),
        ("Altura", "App::PropertyLength", float(altura), "Altura da peça (mm)"),
        ("Profundidade", "App::PropertyLength", float(profundidade),
         "Profundidade/espessura da peça (mm)"),
    ]


# ---------------------------------------------------------------------------
# Peças
# ---------------------------------------------------------------------------


class Terreno(PecaCasa):
    """Laje do terreno com calçada na frente (-Y). Topo em z=0."""

    PROPRIEDADES = [
        ("Largura", "App::PropertyLength", 12000.0, "Largura do terreno (mm)"),
        ("Profundidade", "App::PropertyLength", 16000.0, "Profundidade do terreno (mm)"),
        ("Espessura", "App::PropertyLength", 200.0, "Espessura da laje do terreno (mm)"),
        ("LarguraCalcada", "App::PropertyLength", 2000.0, "Largura da calçada na frente (mm)"),
    ]
    COR_PADRAO = (0.62, 0.72, 0.55)

    def construir(self, obj):
        larg, prof = obj.Largura, obj.Profundidade
        partes = [_box(-larg / 2.0, -prof / 2.0, -obj.Espessura, larg, prof, obj.Espessura)]
        calc = min(obj.LarguraCalcada, prof)
        if calc > 0:
            # Calçada levemente elevada na faixa da frente + meio-fio.
            partes.append(_box(-larg / 2.0, -prof / 2.0, 0, larg, calc, 100))
            partes.append(_box(-larg / 2.0, -prof / 2.0 - 150, -100, larg, 150, 200))
        return _composto(partes)


class Parede(PecaCasa):
    """Parede ou bloco/volume da casa."""

    PROPRIEDADES = _dimensoes(3000, 2800, 150)
    COR_PADRAO = (0.94, 0.93, 0.90)

    def construir(self, obj):
        return _caixa_centrada(obj.Largura, obj.Profundidade, obj.Altura)


class Porta(PecaCasa):
    PROPRIEDADES = _dimensoes(900, 2100, 60)
    COR_PADRAO = (0.45, 0.30, 0.18)

    def construir(self, obj):
        larg, alt, prof = obj.Largura, obj.Altura, obj.Profundidade
        partes = _moldura(larg, alt, prof + 40, 80)
        partes.append(_caixa_centrada(larg - 120, prof, alt - 100, z=50))
        # Maçaneta
        partes.append(_box(larg / 2.0 - 180, -prof / 2.0 - 60, 1000, 140, 40, 40))
        return _composto(partes)


class Janela(PecaCasa):
    PROPRIEDADES = _dimensoes(1500, 1200, 80)
    COR_PADRAO = (0.55, 0.75, 0.85)
    TRANSPARENCIA_PADRAO = 35

    def construir(self, obj):
        larg, alt, prof = obj.Largura, obj.Altura, obj.Profundidade
        partes = _moldura(larg, alt, prof, 70)
        partes.append(_box(-larg / 2.0 + 60, -10, 60, larg - 120, 20, alt - 120))
        # Divisória central + peitoril
        partes.append(_box(-25, -prof / 2.0, 0, 50, prof, alt))
        partes.append(_box(-larg / 2.0 - 60, -prof / 2.0 - 60, -60, larg + 120, prof + 120, 60))
        return _composto(partes)


class JanelaRedonda(PecaCasa):
    PROPRIEDADES = [
        ("Diametro", "App::PropertyLength", 1200.0, "Diâmetro da janela redonda (mm)"),
        ("Profundidade", "App::PropertyLength", 100.0, "Profundidade/espessura (mm)"),
    ]
    COR_PADRAO = (0.55, 0.75, 0.85)
    TRANSPARENCIA_PADRAO = 35

    def construir(self, obj):
        raio = obj.Diametro / 2.0
        prof = obj.Profundidade
        anel = _cilindro_y(raio, prof, raio).cut(_cilindro_y(raio - 80, prof + 20, raio))
        vidro = _cilindro_y(raio - 80, 20, raio)
        cruz_v = _box(-25, -prof / 2.0, 60, 50, prof, obj.Diametro - 120)
        cruz_h = _box(-raio + 60, -prof / 2.0, raio - 25, obj.Diametro - 120, prof, 50)
        return _composto([anel, vidro, cruz_v, cruz_h])


class VidroGrande(PecaCasa):
    """Painel de vidro de piso a teto, típico da fachada moderna."""

    PROPRIEDADES = _dimensoes(3000, 2600, 40)
    COR_PADRAO = (0.45, 0.68, 0.82)
    TRANSPARENCIA_PADRAO = 45

    def construir(self, obj):
        larg, alt, prof = obj.Largura, obj.Altura, obj.Profundidade
        partes = _moldura(larg, alt, prof + 40, 60)
        partes.append(_caixa_centrada(larg - 80, prof, alt - 80, z=40))
        # Montantes verticais a cada ~1 m
        n = max(1, int(larg // 1000))
        for i in range(1, n):
            x = -larg / 2.0 + i * larg / n
            partes.append(_box(x - 25, -(prof + 40) / 2.0, 0, 50, prof + 40, alt))
        return _composto(partes)


class Pedra(PecaCasa):
    """Painel de revestimento em pedra (relevo horizontal simples)."""

    PROPRIEDADES = _dimensoes(3000, 2800, 60) + [
        ("AlturaFileira", "App::PropertyLength", 400.0,
         "Altura de cada fileira de pedra (mm)"),
    ]
    COR_PADRAO = (0.55, 0.50, 0.44)

    def construir(self, obj):
        larg, alt, prof = obj.Largura, obj.Altura, obj.Profundidade
        partes = [_caixa_centrada(larg, prof, alt)]
        fileira = max(100.0, float(obj.AlturaFileira))
        z = fileira
        while z < alt - 20:
            partes.append(_box(-larg / 2.0, -prof / 2.0 - 15, z - 10, larg, 15, 20))
            z += fileira
        return _composto(partes)


class Ripado(PecaCasa):
    """Ripado/brise vertical: ripas geradas parametricamente."""

    PROPRIEDADES = _dimensoes(3000, 2800, 40) + [
        ("LarguraRipa", "App::PropertyLength", 60.0, "Largura de cada ripa (mm)"),
        ("Espacamento", "App::PropertyLength", 120.0,
         "Distância entre o início de uma ripa e a próxima (mm)"),
    ]
    COR_PADRAO = (0.62, 0.45, 0.28)

    def construir(self, obj):
        larg, alt, prof = obj.Largura, obj.Altura, obj.Profundidade
        ripa = max(10.0, float(obj.LarguraRipa))
        passo = max(ripa + 10.0, float(obj.Espacamento))
        partes = []
        x = -larg / 2.0
        while x + ripa <= larg / 2.0 + 1:
            partes.append(_box(x, -prof / 2.0, 0, ripa, prof, alt))
            x += passo
        # Travessas superior e inferior atrás das ripas
        partes.append(_box(-larg / 2.0, prof / 2.0, 0, larg, 30, 60))
        partes.append(_box(-larg / 2.0, prof / 2.0, alt - 60, larg, 30, 60))
        return _composto(partes)


class LajePlatibanda(PecaCasa):
    """Laje com platibanda (mureta) em volta — cobertura da casa moderna."""

    PROPRIEDADES = [
        ("Largura", "App::PropertyLength", 8400.0, "Largura da laje (mm)"),
        ("Profundidade", "App::PropertyLength", 10400.0, "Profundidade da laje (mm)"),
        ("EspessuraLaje", "App::PropertyLength", 200.0, "Espessura da laje (mm)"),
        ("AlturaPlatibanda", "App::PropertyLength", 600.0, "Altura da platibanda (mm)"),
        ("EspessuraPlatibanda", "App::PropertyLength", 150.0,
         "Espessura da mureta da platibanda (mm)"),
    ]
    COR_PADRAO = (0.92, 0.92, 0.92)

    def construir(self, obj):
        larg, prof = obj.Largura, obj.Profundidade
        esp, alt_p, esp_p = obj.EspessuraLaje, obj.AlturaPlatibanda, obj.EspessuraPlatibanda
        partes = [_caixa_centrada(larg, prof, esp)]
        z = esp
        partes.append(_box(-larg / 2.0, -prof / 2.0, z, larg, esp_p, alt_p))
        partes.append(_box(-larg / 2.0, prof / 2.0 - esp_p, z, larg, esp_p, alt_p))
        partes.append(_box(-larg / 2.0, -prof / 2.0, z, esp_p, prof, alt_p))
        partes.append(_box(larg / 2.0 - esp_p, -prof / 2.0, z, esp_p, prof, alt_p))
        return _composto(partes)


class Telhado2Aguas(PecaCasa):
    PROPRIEDADES = [
        ("Largura", "App::PropertyLength", 8000.0, "Largura da casa sob o telhado (mm)"),
        ("Profundidade", "App::PropertyLength", 6000.0, "Profundidade da casa sob o telhado (mm)"),
        ("Altura", "App::PropertyLength", 1500.0, "Altura da cumeeira acima da laje (mm)"),
        ("Beiral", "App::PropertyLength", 500.0, "Beiral em volta (mm)"),
    ]
    COR_PADRAO = (0.72, 0.35, 0.25)

    def construir(self, obj):
        beiral = obj.Beiral
        meia = obj.Profundidade / 2.0 + beiral
        prisma = _prisma_x(
            [(-meia, 0), (meia, 0), (0, obj.Altura)],
            obj.Largura + 2 * beiral,
        )
        cumeeira = Part.makeCylinder(
            90, obj.Largura + 2 * beiral,
            FreeCAD.Vector(-(obj.Largura / 2.0 + beiral), 0, obj.Altura),
            FreeCAD.Vector(1, 0, 0),
        )
        return _composto([prisma, cumeeira])


class Telhado1Agua(PecaCasa):
    PROPRIEDADES = [
        ("Largura", "App::PropertyLength", 8000.0, "Largura da casa sob o telhado (mm)"),
        ("Profundidade", "App::PropertyLength", 6000.0, "Profundidade da casa sob o telhado (mm)"),
        ("Altura", "App::PropertyLength", 800.0, "Altura da parte mais alta (atrás) (mm)"),
        ("Beiral", "App::PropertyLength", 400.0, "Beiral em volta (mm)"),
    ]
    COR_PADRAO = (0.72, 0.35, 0.25)

    def construir(self, obj):
        beiral = obj.Beiral
        meia = obj.Profundidade / 2.0 + beiral
        # Parte baixa na frente (-Y), parte alta atrás (+Y).
        return _prisma_x(
            [(-meia, 0), (meia, 0), (meia, obj.Altura)],
            obj.Largura + 2 * beiral,
        )


class Pergolado(PecaCasa):
    """Pergolado/brise horizontal: vigas sobre a fachada (sem pilares)."""

    PROPRIEDADES = [
        ("Largura", "App::PropertyLength", 4000.0, "Largura do pergolado (mm)"),
        ("Profundidade", "App::PropertyLength", 2000.0, "Quanto avança da fachada (mm)"),
        ("Altura", "App::PropertyLength", 3000.0, "Altura das vigas acima do chão (mm)"),
        ("Espacamento", "App::PropertyLength", 400.0, "Distância entre as vigas (mm)"),
    ]
    COR_PADRAO = (0.62, 0.45, 0.28)

    def construir(self, obj):
        larg, prof, alt = obj.Largura, obj.Profundidade, obj.Altura
        passo = max(100.0, float(obj.Espacamento))
        partes = []
        x = -larg / 2.0
        while x <= larg / 2.0 - 60 + 1:
            partes.append(_box(x, -prof / 2.0, alt, 60, prof, 180))
            x += passo
        # Vigas principais na frente e atrás
        partes.append(_box(-larg / 2.0, -prof / 2.0, alt - 200, larg, 80, 200))
        partes.append(_box(-larg / 2.0, prof / 2.0 - 80, alt - 200, larg, 80, 200))
        return _composto(partes)


class Pilar(PecaCasa):
    PROPRIEDADES = _dimensoes(200, 2800, 200)
    COR_PADRAO = (0.92, 0.92, 0.92)

    def construir(self, obj):
        larg, alt, prof = obj.Largura, obj.Altura, obj.Profundidade
        return _composto([
            _caixa_centrada(larg + 120, prof + 120, 150),
            _caixa_centrada(larg, prof, alt),
            _caixa_centrada(larg + 120, prof + 120, 150, z=alt - 150),
        ])


class PortaoGaragem(PecaCasa):
    PROPRIEDADES = _dimensoes(3000, 2400, 60)
    COR_PADRAO = (0.35, 0.38, 0.42)

    def construir(self, obj):
        larg, alt, prof = obj.Largura, obj.Altura, obj.Profundidade
        partes = _moldura(larg, alt, prof + 40, 80)
        partes.append(_caixa_centrada(larg - 100, prof, alt - 100, z=50))
        z = 400.0
        while z < alt - 100:  # frisos horizontais
            partes.append(_box(-larg / 2.0 + 60, -prof / 2.0 - 15, z, larg - 120, 15, 25))
            z += 400.0
        return _composto(partes)


class Muro(PecaCasa):
    PROPRIEDADES = _dimensoes(4000, 1800, 150)
    COR_PADRAO = (0.88, 0.85, 0.80)

    def construir(self, obj):
        larg, alt, prof = obj.Largura, obj.Altura, obj.Profundidade
        return _composto([
            _caixa_centrada(larg, prof, alt),
            _caixa_centrada(larg, prof + 100, 80, z=alt),  # pingadeira
        ])


class Grade(PecaCasa):
    PROPRIEDADES = _dimensoes(3000, 1500, 40) + [
        ("Espacamento", "App::PropertyLength", 150.0, "Distância entre as barras (mm)"),
    ]
    COR_PADRAO = (0.25, 0.27, 0.30)

    def construir(self, obj):
        larg, alt, prof = obj.Largura, obj.Altura, obj.Profundidade
        passo = max(60.0, float(obj.Espacamento))
        partes = [
            _box(-larg / 2.0, -prof / 2.0, 0, larg, prof, 50),
            _box(-larg / 2.0, -prof / 2.0, alt - 50, larg, prof, 50),
        ]
        x = -larg / 2.0
        while x <= larg / 2.0 - 30 + 1:
            partes.append(_box(x, -15, 0, 30, 30, alt))
            x += passo
        return _composto(partes)


class Arvore(PecaCasa):
    PROPRIEDADES = [
        ("Altura", "App::PropertyLength", 3000.0, "Altura total da árvore (mm)"),
        ("DiametroCopa", "App::PropertyLength", 1800.0, "Diâmetro da copa (mm)"),
    ]
    COR_PADRAO = (0.30, 0.55, 0.30)

    def construir(self, obj):
        alt, raio = obj.Altura, obj.DiametroCopa / 2.0
        tronco_alt = max(400.0, alt - raio * 1.4)
        tronco = Part.makeCylinder(
            90, tronco_alt, FreeCAD.Vector(0, 0, 0), FreeCAD.Vector(0, 0, 1)
        )
        centro = alt - raio
        copas = [
            Part.makeSphere(raio, FreeCAD.Vector(0, 0, centro)),
            Part.makeSphere(raio * 0.7, FreeCAD.Vector(raio * 0.55, 0, centro - raio * 0.35)),
            Part.makeSphere(raio * 0.7, FreeCAD.Vector(-raio * 0.55, 0, centro - raio * 0.35)),
        ]
        return _composto([tronco] + copas)


# Registro: chave -> (classe, nome exibido, ícone)
PECAS = {
    "Terreno": (Terreno, "Terreno", "Casa_Terreno.svg"),
    "Parede": (Parede, "Parede / bloco", "Casa_Parede.svg"),
    "Porta": (Porta, "Porta", "Casa_Porta.svg"),
    "Janela": (Janela, "Janela", "Casa_Janela.svg"),
    "JanelaRedonda": (JanelaRedonda, "Janela redonda", "Casa_JanelaRedonda.svg"),
    "VidroGrande": (VidroGrande, "Vidro grande", "Casa_VidroGrande.svg"),
    "Pedra": (Pedra, "Pedra", "Casa_Pedra.svg"),
    "Ripado": (Ripado, "Ripado vertical", "Casa_Ripado.svg"),
    "LajePlatibanda": (LajePlatibanda, "Laje / platibanda", "Casa_LajePlatibanda.svg"),
    "Telhado2Aguas": (Telhado2Aguas, "Telhado 2 águas", "Casa_Telhado2Aguas.svg"),
    "Telhado1Agua": (Telhado1Agua, "Telhado 1 água", "Casa_Telhado1Agua.svg"),
    "Pergolado": (Pergolado, "Pergolado / brise", "Casa_Pergolado.svg"),
    "Pilar": (Pilar, "Pilar", "Casa_Pilar.svg"),
    "PortaoGaragem": (PortaoGaragem, "Portão de garagem", "Casa_PortaoGaragem.svg"),
    "Muro": (Muro, "Muro", "Casa_Muro.svg"),
    "Grade": (Grade, "Grade", "Casa_Grade.svg"),
    "Arvore": (Arvore, "Árvore", "Casa_Arvore.svg"),
}


def caminho_icone(nome_arquivo):
    """Caminho do ícone SVG da bancada (instalado em Mod/Casa/Resources/icons)."""
    try:
        base = os.path.join(FreeCAD.getResourceDir(), "Mod", "Casa")
    except Exception:
        base = os.path.dirname(os.path.abspath(__file__))
    caminho = os.path.join(base, "Resources", "icons", nome_arquivo)
    if os.path.exists(caminho):
        return caminho
    # Durante o desenvolvimento, os ícones ficam ao lado deste arquivo.
    local = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "Resources", "icons", nome_arquivo
    )
    return local if os.path.exists(local) else caminho


class ViewProviderPeca:
    """Aplica Cor/Transparencia da peça no objeto visual."""

    def __init__(self, vobj, icone=None):
        self.icone = icone
        vobj.Proxy = self

    def attach(self, vobj):
        self.aplicar(vobj)

    def aplicar(self, vobj):
        try:
            obj = vobj.Object
            if hasattr(obj, "Cor"):
                vobj.ShapeColor = obj.Cor
            if hasattr(obj, "Transparencia"):
                vobj.Transparency = int(obj.Transparencia)
        except Exception:
            pass

    def updateData(self, obj, prop):
        if prop in ("Cor", "Transparencia") and getattr(obj, "ViewObject", None):
            self.aplicar(obj.ViewObject)

    def onChanged(self, vobj, prop):
        return None

    def getIcon(self):
        return caminho_icone(self.icone) if self.icone else ""

    def dumps(self):
        return {"icone": self.icone}

    def loads(self, state):
        if isinstance(state, dict):
            self.icone = state.get("icone")
        return None


def criar_peca(doc, chave, rotulo=None, posicao=(0, 0, 0), rotacao_z=0, **propriedades):
    """Cria uma peça da bancada no documento e devolve o objeto."""
    classe, nome, icone = PECAS[chave]
    obj = doc.addObject("Part::FeaturePython", chave)
    classe(obj)
    obj.Label = rotulo or nome
    for prop, valor in propriedades.items():
        setattr(obj, prop, valor)
    if rotacao_z:
        obj.Placement = FreeCAD.Placement(
            FreeCAD.Vector(*posicao), FreeCAD.Rotation(FreeCAD.Vector(0, 0, 1), rotacao_z)
        )
    else:
        obj.Placement = FreeCAD.Placement(FreeCAD.Vector(*posicao), FreeCAD.Rotation())
    if getattr(obj, "ViewObject", None) is not None:
        ViewProviderPeca(obj.ViewObject, icone)
    return obj
