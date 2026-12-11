# Bancada Casa — TD Tech

Bancada para montar casas e fachadas **peça por peça**, em português,
dentro do TD Tech (fork do FreeCAD by TD Labs). Pensada para o estilo
moderno: platibanda, painel de pedra, vidro grande, ripado vertical,
pergolado e janela redonda — mas também tem o clássico com telhado.

## Como usar

1. No seletor de bancadas, escolha **Casa**.
2. Comece por um modelo pronto ou monte do zero:
   - **Casa moderna (referência)** — casa 8×10 m montada: volume,
     platibanda, pedra, vidro grande, ripado, pergolado com pilares,
     janela redonda, porta, janelas laterais, terreno com calçada e
     2 árvores.
   - **Casa clássica** — telhado 2 águas, porta central, janelas
     simétricas, varanda, muro, grade e portão de garagem.
   - **Começar em branco** — só o terreno, para montar peça por peça.
3. Para adicionar peças, use a barra **Casa - Peças** ou o menu
   **Casa → Peças**. A peça nasce na origem; mova e gire com as
   ferramentas normais do programa (a frente da casa olha para -Y).
4. Selecione a peça e ajuste as medidas nas **propriedades**:
   `Largura`, `Altura`, `Profundidade`, `Cor`, `Transparencia` e as
   medidas próprias de cada peça (ex.: `Espacamento` do ripado,
   `Diametro` da janela redonda, `Beiral` do telhado). Tudo em
   **milímetros** (3000 = 3 m). A peça se reconstrói sozinha.

## Peças

Terreno (com calçada) · Parede / bloco · Porta · Janela ·
Janela redonda · Vidro grande · Pedra · Ripado vertical ·
Laje / platibanda · Telhado 2 águas · Telhado 1 água ·
Pergolado / brise · Pilar · Portão de garagem · Muro · Grade · Árvore

## Vistas e imagem

- **Ver fachada** — câmera frontal ortográfica enquadrada, pronta para
  conferir a fachada de frente.
- **Ver perspectiva** — vista isométrica enquadrada.
- **Exportar imagem da fachada** — salva um PNG (1920×1080) da vista
  ativa. Dica: clique em **Ver fachada** antes para a imagem sair de
  frente.

## Limitações da v1

- As peças são sólidos simples de apresentação: porta/janela/vidro são
  aplicados **sobre** a parede, sem abrir vão de verdade no bloco.
- Uma cor por peça (sem textura de pedra/madeira de verdade; a pedra tem
  relevo de fileiras).
- Sem cotas, cortes nem prancha automática ainda — isso é a v2
  (TechDraw: fachada frontal/lateral, planta e cortes a partir do
  modelo).
- Os modelos prontos são um ponto de partida editável, não um projeto
  executivo.
