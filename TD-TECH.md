# TD Tech — notas do fork

O **TD Tech** (by **TD Labs**) é um fork do
[FreeCAD](https://github.com/FreeCAD/FreeCAD) (LGPL-2.1-or-later) voltado para
projetos de casas: plantas, fachadas, cortes e perspectivas.

Este documento registra o rebrand da **Fase 1** (branch `td-tech-brand`):
o programa passa a se apresentar como TD Tech sem quebrar a compilação nem a
compatibilidade de arquivos e módulos.

## Princípio do rebrand

Só muda o que o usuário **vê**: nome exibido, splash, ícone, tela "Sobre",
README, instalador. Identificadores internos continuam `FreeCAD` de propósito.

## O que foi alterado

### Nome e versão

- `version.json`: `name` = `TDTech`, versão interna `27.1.0`, sufixo `dev` (alinhada ao upstream).
  - Atenção: esse `name` **não é só exibição** — o `CMakeLists.txt` da raiz faz
    `project(${_PROJECT_NAME})` e o `src/Tools/sync_version.py` propaga o nome
    para empacotamento (ex.: `Name:` do spec Fedora, em minúsculas). Um nome
    com espaço ("TD Tech") quebraria o `project()` do CMake e o nome do
    pacote RPM. Por isso o identificador é `TDTech` e o nome de exibição
    "TD Tech" é aplicado nas superfícies visuais (abaixo).
  - A versão chegou a ser reiniciada para 1.0.0, mas a primeira compilação
    completa mostrou o custo: 2 de 3.993 testes falharam porque o programa
    se apresentava como mais antigo que o formato atual dos documentos
    (migração BIM exigindo >= 1.1 e alfa de cor perdido na restauração).
    Decisão: numeração interna alinhada ao upstream (27.1.0dev); "1.0" pode
    ser usado como versão comercial do TD Tech nas superfícies de venda.
- `pixi.toml`: nome/versão/descrição do workspace acompanhando `version.json`.
- `package/fedora/freecad.spec`: `Name: tdtech`, `Version: 27.1.0~dev`
  (mesmo resultado que `sync_version.py --update` produziria).

### Nome de exibição no programa

- `src/Gui/Application.cpp` (`setAppNameAndIcon`):
  `QApplication::setApplicationDisplayName("TD Tech")`.
  `applicationName` e `organizationName` **não** foram tocados: eles dirigem
  QSettings e caminhos de configuração.
- `src/Gui/MainWindow.cpp` (`setWindowTitle`): o título da janela usa o
  display name ("TD Tech 27.1.0dev", "arquivo.FCStd - TD Tech ...").
- `src/Gui/SplashScreen.cpp`: o título do splash vem do display name e a
  condição do wordmark passou de `"FreeCAD"` para `"TD Tech"` (a versão
  continua desenhada por código, alinhada à direita em x=418, baseline y=158;
  a arte nova deixa essa linha livre).
- `src/Gui/Dialogs/DlgAbout.cpp`: a linha de autor do "Sobre" usa o display
  name; abas de créditos/licenças/bibliotecas intactas.
- `src/Gui/Dialogs/AboutApplication.ui`: nova linha de crédito
  "TD Tech — Desenvolvido por TD Labs · Baseado no FreeCAD (LGPL)".
- `src/Main/MainGui.cpp`: `MaintainerUrl` aponta para o fork
  (link do "Sobre"); cores do splash nos azuis da marca
  (`SplashTextColor #4095C9`, `SplashInfoColor #123A5F`).
- `src/Main/freecad.rc.cmake` / `freecadCmd.rc.cmake` (Windows):
  `ProductName` = "TD Tech", `CompanyName` = "TD Labs", descrição menciona a
  base FreeCAD. `InternalName`/`OriginalFilename` continuam `FreeCAD.exe` /
  `FreeCADCmd.exe`.

### Arte (original, TD Labs — fachada moderna azul #4095c9/#89cff0)

Mesmos nomes de arquivo e tamanhos; só a arte mudou:

- Splash: `src/Gui/Icons/freecadsplash.svg` (viewBox 480×220, mesmo do
  original; casa com platibanda, pedra, vidro, ripado, janela redonda,
  pergolado + "TD Tech / by TD Labs").
- Ícone do app: `src/Gui/Icons/freecad.svg` (48×48) e
  `freecad-icon-16/32/48/64.png`.
- Ícone de documento: `src/Gui/Icons/freecad-doc.svg` (64×64) e
  `freecad-doc.png` (64×64).
- Windows: `src/Main/icon.ico`, `package/WindowsInstaller/icons/FreeCAD.ico`,
  `FreeCAD-clean.ico`, `FreeCAD-icon.bmp` (128×128),
  `FreeCAD-icon-57px-height.bmp` (57×57),
  `package/WindowsInstaller/graphics/banner.bmp` (164×314) + `banner.svg`,
  `header.bmp` (150×57).
- macOS: `freecad.icns`, `freecad-doc.icns`, `freecad-script.icns` em
  `package/bundle/osx/resources/` e `src/MacAppBundle/FreeCAD.app/Contents/Resources/`.
- `src/Doc/sphinx/_static/favicon.ico`.
- Não gerado: `package/WindowsInstaller/icons/FreeCAD-icon.xcf` (fonte do
  GIMP; é só arquivo-fonte de arte, não entra no instalador).

### Instalador Windows (`package/WindowsInstaller/`)

- `include/declarations.nsh`: novo `APP_DISPLAY_NAME "TD Tech"` usado nos
  textos visíveis (atalho, instalar/desinstalar, copyright, site do fork).
  `APP_NAME` continua vindo de `ExeName` (= `FreeCAD`) porque dirige
  `bin\FreeCAD.exe`, chaves de registro e pasta de instalação.
- `include/gui.nsh`: nome do instalador, `ProductName`, `CompanyName`
  (TD Labs) e link final apontando para o fork.
- `include/init.nsh`: nome da seção principal e mensagem de requisito do
  Windows com o display name.
- `lang/*.nsh` (26 arquivos): "FreeCAD" → "TD Tech" **só dentro dos textos**
  exibidos; identificadores (ex.: `UnFreeCADPreferencesTitle`) e comentários
  foram mantidos.

### Linux / macOS (metadados)

- `src/XDGData/org.freecad.FreeCAD.desktop`: `Name=TD Tech` e comentário em
  português. Nome do arquivo, `Exec`, `Icon` e `StartupWMClass` mantidos.
- `src/XDGData/org.freecad.FreeCAD.metainfo.xml.in`: nome, resumo,
  desenvolvedor (TD Labs), homepage/bugtracker/vcs do fork. `<id>` mantido.
- `Info.plist` (MacAppBundle e template do bundle): `CFBundleDisplayName`
  = "TD Tech". `CFBundleExecutable`/`CFBundleIdentifier` mantidos.

### README

- `README.md` reescrito em português como TD Tech by TD Labs, explicando que
  é baseado no FreeCAD (LGPL, créditos e link upstream). Badges e links de
  release do FreeCAD removidos (não são nossos); documentação/wiki do
  FreeCAD mantidas como referência, identificadas como do projeto original.

## O que foi mantido de propósito (compatibilidade)

- Módulos, namespaces C++, bibliotecas e executáveis internos (`FreeCAD.exe`,
  `FreeCADCmd.exe`, `FreeCADGui`, etc.).
- Extensão e formato de arquivo `.FCStd` (e `.FCStd1`, `.FCBak`, `.FCMacro`).
- `ExeName`/`ExeVendor` = `FreeCAD` em `src/Main/MainGui.cpp` e
  `MainCmd.cpp`: dirigem a pasta de configuração do usuário, nome do log e
  `APP_NAME` do instalador. Trocar isso criaria um perfil novo e quebraria
  associações/registro existentes — decisão para uma fase futura, se um dia
  quisermos perfil separado do FreeCAD.
- `AppIcon` = `freecad`, `SplashScreen` = `freecadsplash`, nomes dos arquivos
  de ícone/splash e entradas em `resource.qrc`.
- `DesktopFileName` = `org.freecad.FreeCAD`, IDs de metadados e ícones
  hicolor instalados como `org.freecad.FreeCAD.*`.
- Chaves de parâmetro, diretórios de configuração e identificadores de
  formato que contêm "FreeCAD".
- Banner de copyright e abas de créditos/licenças do "Sobre" (atribuição
  LGPL ao FreeCAD e contribuidores).
- Textos internos da interface (menus, bancadas) que mencionam FreeCAD:
  são milhares de strings traduzidas; a troca é trabalho de uma fase de
  tradução/strings própria, não deste rebrand.

## Como sincronizar com o upstream no futuro

```bash
git remote add upstream https://github.com/FreeCAD/FreeCAD.git
git fetch upstream
git checkout main
git merge upstream/main   # ou rebase, conforme a estratégia do momento
```

- Manter as mudanças TD Tech concentradas em poucos arquivos (os listados
  acima) para o merge ser barato. Ao mesclar, conferir principalmente:
  `version.json`, splash/ícones, `SplashScreen.cpp`, `MainWindow.cpp`,
  `Application.cpp`, `DlgAbout.cpp`, instalador e README.
- Depois de cada sincronização, rodar `python src/Tools/sync_version.py --check`
  e ajustar `pixi.toml` / `package/fedora/freecad.spec` se necessário.
- Nunca aceitar um merge que apague os créditos/licença do FreeCAD.

## Bancada Casa v1

Nova bancada Python em `src/Mod/Casa/` (opção `BUILD_CASA`, ligada por
padrão, depende só de `BUILD_PART`), aparece no seletor como **Casa**:

- 17 peças paramétricas (`Part::FeaturePython`, propriedades em
  português, medidas em mm): terreno com calçada, parede/bloco, porta,
  janela, janela redonda, vidro grande, pedra, ripado vertical,
  laje/platibanda, telhado 2 águas, telhado 1 água, pergolado/brise,
  pilar, portão de garagem, muro, grade e árvore.
- Modelos prontos: **Casa moderna (referência)** 8×10 m, **Casa
  clássica** e **Começar em branco** (só terreno), agrupados com nomes
  claros.
- Vistas: **Ver fachada** (frontal ortográfica enquadrada), **Ver
  perspectiva** (isométrica) e **Exportar imagem da fachada** (PNG da
  vista ativa).
- Ícones SVG originais azuis em `src/Mod/Casa/Resources/icons/`;
  documentação em `src/Mod/Casa/README.md`.
- Limitações v1: peças de apresentação sobre a parede (sem abrir vão),
  uma cor por peça, sem cotas/prancha automática.

## Próximos passos

1. Fazer a **primeira compilação** (Windows x86_64 via GitHub Actions:
   workflow "FreeCAD CI approved" na branch `td-tech-brand`) para
   validar rebrand + Bancada Casa de ponta a ponta e gerar o primeiro
   instalador TD Tech.
2. Conferir visualmente splash, ícone, título da janela, tela "Sobre" e
   a Bancada Casa (peças, modelos, vistas) no build real; ajustar o que
   precisar.
3. Bancada Casa v2: prancha TechDraw automática (fachadas, planta,
   cortes), cotas, abertura de vãos e biblioteca de modelos.
4. Decidir, com o build na mão: perfil de configuração próprio (trocar
   `ExeName`/`ExeVendor`) e estratégia de versão para addons.
