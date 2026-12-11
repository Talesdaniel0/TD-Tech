# SPDX-License-Identifier: LGPL-2.1-or-later
# TD Tech — Bancada Casa (by TD Labs, baseado no FreeCAD)
"""Comandos da Bancada Casa: peças, modelos prontos e vistas.

Todos os textos em português. Cada comando de peça cria a peça na origem;
o usuário move/gira com as ferramentas normais e ajusta as medidas nas
propriedades (Largura, Altura, Profundidade, Cor...).
"""

import FreeCAD
import FreeCADGui as Gui

import CasaObjects
from CasaObjects import PECAS, caminho_icone, criar_peca

__title__ = "TD Tech - Bancada Casa - comandos"
__author__ = "TD Labs"


def _documento():
    doc = FreeCAD.ActiveDocument
    if doc is None:
        doc = FreeCAD.newDocument("Casa")
    return doc


def _selecionar(obj):
    try:
        Gui.Selection.clearSelection()
        Gui.Selection.addSelection(obj)
    except Exception:
        pass


def _vista_ativa():
    try:
        return Gui.ActiveDocument.ActiveView
    except Exception:
        return None


# ---------------------------------------------------------------------------
# Comandos de peças (um por peça registrada em CasaObjects.PECAS)
# ---------------------------------------------------------------------------


def _comando_peca(chave):
    _, nome, icone = PECAS[chave]

    class ComandoPeca:
        def GetResources(self):
            return {
                "Pixmap": caminho_icone(icone),
                "MenuText": nome,
                "ToolTip": "Criar {} (ajuste as medidas nas propriedades)".format(nome),
            }

        def Activated(self):
            doc = _documento()
            doc.openTransaction("Casa: " + nome)
            try:
                obj = criar_peca(doc, chave)
                doc.recompute()
            finally:
                doc.commitTransaction()
            _selecionar(obj)

        def IsActive(self):
            return True

    return ComandoPeca()


# ---------------------------------------------------------------------------
# Modelos prontos
# ---------------------------------------------------------------------------


def _grupo(doc, rotulo, objetos):
    grupo = doc.addObject("App::DocumentObjectGroup", "ModeloCasa")
    grupo.Label = rotulo
    grupo.Group = objetos
    return grupo


def modelo_moderna(doc):
    """Casa moderna 8x10 m no estilo da referência: platibanda, pedra,
    vidro grande, ripado, pergolado e janela redonda. Frente para -Y."""
    o = []
    o.append(criar_peca(doc, "Terreno", "Terreno", (0, 0, 0),
                        Largura=12000, Profundidade=16000))
    # Volume principal 8 x 10 m, pé-direito 3,2 m; frente em y=-4000.
    o.append(criar_peca(doc, "Parede", "Volume principal", (0, 1000, 0),
                        Largura=8000, Altura=3200, Profundidade=10000))
    o.append(criar_peca(doc, "LajePlatibanda", "Laje / platibanda", (0, 1000, 3200),
                        Largura=8400, Profundidade=10400))
    # Fachada (y = -4000): pedra à esquerda, vidro à direita.
    o.append(criar_peca(doc, "Pedra", "Painel de pedra", (-2600, -4060, 0),
                        Largura=2600, Altura=3200))
    o.append(criar_peca(doc, "JanelaRedonda", "Janela redonda", (-2600, -4120, 1500),
                        Diametro=1200))
    o.append(criar_peca(doc, "Porta", "Porta de entrada", (-700, -4060, 0),
                        Largura=1100, Altura=2400))
    o.append(criar_peca(doc, "VidroGrande", "Vidro grande", (1900, -4040, 200),
                        Largura=3800, Altura=2800))
    o.append(criar_peca(doc, "Ripado", "Ripado vertical", (3300, -4180, 0),
                        Largura=1400, Altura=3200))
    o.append(criar_peca(doc, "Pergolado", "Pergolado", (1900, -5050, 0),
                        Largura=4200, Profundidade=2100, Altura=3000))
    o.append(criar_peca(doc, "Pilar", "Pilar do pergolado (esq.)", (-100, -6000, 0),
                        Altura=3000))
    o.append(criar_peca(doc, "Pilar", "Pilar do pergolado (dir.)", (3900, -6000, 0),
                        Altura=3000))
    # Janelas laterais
    o.append(criar_peca(doc, "Janela", "Janela lateral esquerda",
                        (-4040, 1000, 1100), rotacao_z=90, Largura=1800))
    o.append(criar_peca(doc, "Janela", "Janela lateral direita",
                        (4040, 1000, 1100), rotacao_z=90, Largura=1800))
    o.append(criar_peca(doc, "Arvore", "Árvore (esq.)", (-4700, -5600, 0), Altura=3400))
    o.append(criar_peca(doc, "Arvore", "Árvore (dir.)", (5000, -5200, 0), Altura=3000))
    return _grupo(doc, "Casa moderna (referência)", o)


def modelo_classica(doc):
    """Casa clássica: telhado 2 águas, porta central, janelas simétricas,
    muro e portão de garagem na frente."""
    o = []
    o.append(criar_peca(doc, "Terreno", "Terreno", (0, 0, 0),
                        Largura=12000, Profundidade=16000))
    o.append(criar_peca(doc, "Parede", "Volume principal", (0, 500, 0),
                        Largura=8000, Altura=3000, Profundidade=9000))
    o.append(criar_peca(doc, "Telhado2Aguas", "Telhado 2 águas", (0, 500, 3000),
                        Largura=8000, Profundidade=9000, Altura=1800))
    # Frente em y=-4000
    o.append(criar_peca(doc, "Porta", "Porta de entrada", (0, -4060, 0),
                        Largura=1000, Altura=2200))
    o.append(criar_peca(doc, "Janela", "Janela (esq.)", (-2500, -4040, 1000),
                        Largura=1600))
    o.append(criar_peca(doc, "Janela", "Janela (dir.)", (2500, -4040, 1000),
                        Largura=1600))
    o.append(criar_peca(doc, "Pilar", "Pilar da varanda (esq.)", (-1400, -5200, 0),
                        Altura=2800))
    o.append(criar_peca(doc, "Pilar", "Pilar da varanda (dir.)", (1400, -5200, 0),
                        Altura=2800))
    o.append(criar_peca(doc, "Pergolado", "Cobertura da varanda", (0, -4700, 0),
                        Largura=3400, Profundidade=1600, Altura=2800))
    # Muro frontal com portão de garagem à direita e grade à esquerda
    o.append(criar_peca(doc, "Muro", "Muro (esq.)", (-4500, -7000, 0),
                        Largura=3000, Altura=1800))
    o.append(criar_peca(doc, "Grade", "Grade (centro)", (-1000, -7000, 0),
                        Largura=4000, Altura=1500))
    o.append(criar_peca(doc, "PortaoGaragem", "Portão de garagem", (3500, -7000, 0),
                        Largura=3200, Altura=2200))
    o.append(criar_peca(doc, "Muro", "Muro (dir.)", (5600, -7000, 0),
                        Largura=1000, Altura=1800))
    o.append(criar_peca(doc, "Arvore", "Árvore", (-4800, -5400, 0), Altura=3600))
    return _grupo(doc, "Casa clássica", o)


def modelo_branco(doc):
    """Começar em branco: só o terreno para montar peça por peça."""
    terreno = criar_peca(doc, "Terreno", "Terreno", (0, 0, 0))
    return _grupo(doc, "Casa em branco", [terreno])


class _ComandoModelo:
    rotulo = ""
    icone = ""
    funcao = None

    def GetResources(self):
        return {
            "Pixmap": caminho_icone(self.icone),
            "MenuText": self.rotulo,
            "ToolTip": "Inserir modelo pronto: " + self.rotulo,
        }

    def Activated(self):
        doc = _documento()
        doc.openTransaction("Casa: " + self.rotulo)
        try:
            grupo = self.funcao(doc)
            doc.recompute()
        finally:
            doc.commitTransaction()
        _selecionar(grupo)
        ver_perspectiva()

    def IsActive(self):
        return True


class ComandoModeloModerna(_ComandoModelo):
    rotulo = "Casa moderna (referência)"
    icone = "Casa_ModeloModerna.svg"
    funcao = staticmethod(modelo_moderna)


class ComandoModeloClassica(_ComandoModelo):
    rotulo = "Casa clássica"
    icone = "Casa_ModeloClassica.svg"
    funcao = staticmethod(modelo_classica)


class ComandoModeloBranco(_ComandoModelo):
    rotulo = "Começar em branco"
    icone = "Casa_ModeloBranco.svg"
    funcao = staticmethod(modelo_branco)


# ---------------------------------------------------------------------------
# Vistas e exportação de imagem
# ---------------------------------------------------------------------------


def ver_fachada():
    """Câmera frontal ortográfica enquadrada (a fachada olha para -Y)."""
    vista = _vista_ativa()
    if vista is None:
        FreeCAD.Console.PrintWarning("Casa: nenhuma vista 3D ativa.\n")
        return
    try:
        vista.setCameraType("Orthographic")
    except Exception:
        pass
    try:
        vista.viewFront()
        vista.fitAll()
    except Exception as erro:
        FreeCAD.Console.PrintWarning("Casa: não consegui enquadrar a fachada (%s).\n" % erro)


def ver_perspectiva():
    vista = _vista_ativa()
    if vista is None:
        return
    try:
        vista.setCameraType("Perspective")
    except Exception:
        pass
    try:
        vista.viewIsometric()
        vista.fitAll()
    except Exception as erro:
        FreeCAD.Console.PrintWarning("Casa: não consegui a perspectiva (%s).\n" % erro)


def exportar_imagem():
    """Salva um PNG da vista ativa (use 'Ver fachada' antes, se quiser)."""
    vista = _vista_ativa()
    if vista is None:
        FreeCAD.Console.PrintWarning("Casa: nenhuma vista 3D ativa para exportar.\n")
        return
    try:
        from PySide6 import QtWidgets
    except ImportError:
        try:
            from PySide2 import QtWidgets
        except ImportError:
            FreeCAD.Console.PrintWarning("Casa: Qt indisponível para o diálogo de salvar.\n")
            return
    caminho, _ = QtWidgets.QFileDialog.getSaveFileName(
        None, "Exportar imagem da fachada", "fachada.png", "Imagem PNG (*.png)"
    )
    if not caminho:
        return
    if not caminho.lower().endswith(".png"):
        caminho += ".png"
    try:
        vista.saveImage(caminho, 1920, 1080, "Current")
        FreeCAD.Console.PrintMessage("Casa: imagem salva em %s\n" % caminho)
    except Exception as erro:
        FreeCAD.Console.PrintWarning("Casa: falha ao salvar a imagem (%s).\n" % erro)


class ComandoVerFachada:
    def GetResources(self):
        return {
            "Pixmap": caminho_icone("Casa_VerFachada.svg"),
            "MenuText": "Ver fachada",
            "ToolTip": "Vista frontal ortográfica da fachada, enquadrada",
        }

    def Activated(self):
        ver_fachada()

    def IsActive(self):
        return _vista_ativa() is not None


class ComandoVerPerspectiva:
    def GetResources(self):
        return {
            "Pixmap": caminho_icone("Casa_VerPerspectiva.svg"),
            "MenuText": "Ver perspectiva",
            "ToolTip": "Vista isométrica enquadrada",
        }

    def Activated(self):
        ver_perspectiva()

    def IsActive(self):
        return _vista_ativa() is not None


class ComandoExportarImagem:
    def GetResources(self):
        return {
            "Pixmap": caminho_icone("Casa_ExportarImagem.svg"),
            "MenuText": "Exportar imagem da fachada",
            "ToolTip": "Salvar PNG da vista ativa",
        }

    def Activated(self):
        exportar_imagem()

    def IsActive(self):
        return _vista_ativa() is not None


# ---------------------------------------------------------------------------
# Registro dos comandos
# ---------------------------------------------------------------------------

COMANDOS_PECAS = []
for _chave in PECAS:
    _nome = "Casa_" + _chave
    Gui.addCommand(_nome, _comando_peca(_chave))
    COMANDOS_PECAS.append(_nome)

COMANDOS_MODELOS = ["Casa_ModeloModerna", "Casa_ModeloClassica", "Casa_ModeloBranco"]
Gui.addCommand("Casa_ModeloModerna", ComandoModeloModerna())
Gui.addCommand("Casa_ModeloClassica", ComandoModeloClassica())
Gui.addCommand("Casa_ModeloBranco", ComandoModeloBranco())

COMANDOS_VISTAS = ["Casa_VerFachada", "Casa_VerPerspectiva", "Casa_ExportarImagem"]
Gui.addCommand("Casa_VerFachada", ComandoVerFachada())
Gui.addCommand("Casa_VerPerspectiva", ComandoVerPerspectiva())
Gui.addCommand("Casa_ExportarImagem", ComandoExportarImagem())
