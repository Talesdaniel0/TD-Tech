# SPDX-License-Identifier: LGPL-2.1-or-later
# TD Tech — Bancada Casa (by TD Labs, baseado no FreeCAD)
# Bancada 100% Python: só copia scripts e ícones, sem compilar nada.

set(Casa_Scripts
    Init.py
    CasaObjects.py
    README.md
)

if(BUILD_GUI)
    list(APPEND Casa_Scripts InitGui.py CasaCommands.py)
endif(BUILD_GUI)

set(Casa_Icons
    Resources/icons/CasaWorkbench.svg
    Resources/icons/Casa_Terreno.svg
    Resources/icons/Casa_Parede.svg
    Resources/icons/Casa_Porta.svg
    Resources/icons/Casa_Janela.svg
    Resources/icons/Casa_JanelaRedonda.svg
    Resources/icons/Casa_VidroGrande.svg
    Resources/icons/Casa_Pedra.svg
    Resources/icons/Casa_Ripado.svg
    Resources/icons/Casa_LajePlatibanda.svg
    Resources/icons/Casa_Telhado2Aguas.svg
    Resources/icons/Casa_Telhado1Agua.svg
    Resources/icons/Casa_Pergolado.svg
    Resources/icons/Casa_Pilar.svg
    Resources/icons/Casa_PortaoGaragem.svg
    Resources/icons/Casa_Muro.svg
    Resources/icons/Casa_Grade.svg
    Resources/icons/Casa_Arvore.svg
    Resources/icons/Casa_ModeloModerna.svg
    Resources/icons/Casa_ModeloClassica.svg
    Resources/icons/Casa_ModeloBranco.svg
    Resources/icons/Casa_VerFachada.svg
    Resources/icons/Casa_VerPerspectiva.svg
    Resources/icons/Casa_ExportarImagem.svg
)

add_custom_target(CasaScripts ALL
    SOURCES ${Casa_Scripts} ${Casa_Icons}
)

fc_target_copy_resource(CasaScripts
    ${CMAKE_CURRENT_SOURCE_DIR}
    ${CMAKE_BINARY_DIR}/Mod/Casa
    ${Casa_Scripts})

fc_copy_sources(CasaScripts "${CMAKE_BINARY_DIR}/${CMAKE_INSTALL_DATADIR}/Mod/Casa" ${Casa_Icons})

INSTALL(
    FILES
        ${Casa_Scripts}
    DESTINATION
        Mod/Casa
)

INSTALL(
    FILES
        ${Casa_Icons}
    DESTINATION
        "${CMAKE_INSTALL_DATADIR}/Mod/Casa/Resources/icons"
)
