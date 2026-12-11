<a href="https://github.com/Talesdaniel0/TD-Tech"><img src="/src/Gui/Icons/freecad.svg" height="100px" width="100px"></a>

# TD Tech

### CAD 3D para casas, plantas e fachadas — by TD Labs

O **TD Tech** é um programa de CAD 3D voltado para projetos de casas:
plantas baixas, fachadas, cortes e perspectivas, com interface em português
e ferramentas pensadas para montar a fachada peça por peça.

Ele é um **fork do [FreeCAD](https://github.com/FreeCAD/FreeCAD)**, o modelador
3D paramétrico livre e de código aberto. Todo o crédito pela base do programa
é da comunidade FreeCAD: o TD Tech mantém a licença **LGPL-2.1-or-later** do
projeto original, os créditos dos autores e a compatibilidade de arquivos
(`.FCStd`) e de módulos. Não somos o projeto FreeCAD oficial nem falamos por ele.

[Repositório do TD Tech](https://github.com/Talesdaniel0/TD-Tech) •
[Projeto original (FreeCAD)](https://github.com/FreeCAD/FreeCAD) •
[Documentação do FreeCAD](https://wiki.freecad.org) •
[Como o rebrand foi feito](TD-TECH.md)

## O que o TD Tech é

* **Modelador 3D paramétrico** — desenhe em 2D, levante em 3D e altere o
  projeto mudando parâmetros, sem refazer tudo.
* **Foco em casas** — plantas, fachadas (platibanda, pedra, vidro, ripado,
  pergolado), cortes e pranchas para apresentar ao cliente.
* **Multiplataforma** — Windows, macOS e Linux.
* **Tecnologia herdada do FreeCAD**:
    * **OpenCASCADE** — núcleo de geometria
    * **Coin3D** — visualização 3D
    * **Python** — API ampla de automação e macros
    * **Qt** — interface gráfica

## Instalação

Ainda não há instalador oficial do TD Tech publicado. A primeira compilação
será feita a partir deste repositório (veja os próximos passos em
[TD-TECH.md](TD-TECH.md)). Enquanto isso, quem quiser testar a base pode
usar o [FreeCAD oficial](https://github.com/FreeCAD/FreeCAD/releases/latest) —
os arquivos `.FCStd` são compatíveis.

## Compilando a partir do código

O processo de compilação é o mesmo do FreeCAD. Veja o
[Developers Handbook – Building FreeCAD](https://www.freecad.org/dev/setup/build/)
para as instruções completas por plataforma.

## Créditos e licença

* Base: **FreeCAD** — © 2001–hoje, contribuidores do FreeCAD.
  Projeto original: https://github.com/FreeCAD/FreeCAD
* TD Tech: marca, identidade visual e adaptações por **TD Labs**.
* Licença: **LGPL-2.1-or-later** (arquivo [LICENSE](LICENSE)), a mesma do
  projeto original. Bibliotecas de terceiros mantêm suas próprias licenças,
  listadas na tela "Sobre" do programa.

## Ajuda e documentação

A documentação do FreeCAD vale para o TD Tech, já que a base é a mesma:

- [Primeiros passos](https://wiki.freecad.org/Getting_started)
- [Lista de recursos](https://wiki.freecad.org/Feature_list)
- [Perguntas frequentes](https://wiki.freecad.org/FAQ/en)
- [Bancadas de trabalho (workbenches)](https://wiki.freecad.org/Workbenches)
- [Scripts em Python](https://wiki.freecad.org/Power_users_hub)
- [Fórum do FreeCAD](https://forum.freecad.org)

Problemas específicos do TD Tech devem ser reportados neste repositório;
problemas da base podem ser consultados no
[bug tracker do FreeCAD](https://github.com/FreeCAD/FreeCAD/issues).
