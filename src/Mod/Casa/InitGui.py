# SPDX-License-Identifier: LGPL-2.1-or-later
# TD Tech — Bancada Casa (by TD Labs, baseado no FreeCAD)
"""Inicialização gráfica da Bancada Casa.

Aparece no seletor de bancadas como "Casa": montar a fachada peça por
peça, modelos prontos e vistas, tudo em português.
"""

import os

import FreeCAD
import FreeCADGui as Gui


class CasaWorkbench(Gui.Workbench):
    """Bancada Casa do TD Tech."""

    def __init__(self):
        diretorio = os.path.join(FreeCAD.getResourceDir(), "Mod", "Casa")
        icone = os.path.join(diretorio, "Resources", "icons", "CasaWorkbench.svg")
        if not os.path.exists(icone):
            # Desenvolvimento: ícone ao lado deste arquivo.
            icone = os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "Resources", "icons", "CasaWorkbench.svg",
            )
        self.__class__.Icon = icone
        self.__class__.MenuText = "Casa"
        self.__class__.ToolTip = (
            "Montar casas e fachadas peça por peça, com modelos prontos"
        )

    def Initialize(self):
        import CasaCommands

        self.appendToolbar("Casa - Modelos", CasaCommands.COMANDOS_MODELOS)
        self.appendToolbar("Casa - Peças", CasaCommands.COMANDOS_PECAS)
        self.appendToolbar("Casa - Vistas", CasaCommands.COMANDOS_VISTAS)

        self.appendMenu("Casa", CasaCommands.COMANDOS_MODELOS)
        self.appendMenu(["Casa", "Peças"], CasaCommands.COMANDOS_PECAS)
        self.appendMenu("Casa", CasaCommands.COMANDOS_VISTAS)

        FreeCAD.Console.PrintMessage("Bancada Casa carregada.\n")

    def Activated(self):
        return None

    def Deactivated(self):
        return None

    def ContextMenu(self, recipient):
        return None

    def GetClassName(self):
        return "Gui::PythonWorkbench"


Gui.addWorkbench(CasaWorkbench)
