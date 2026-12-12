---
name: retro-poster-sites
description: Use ao criar ou revisar sites, páginas de campanha e portfólios que peçam estética de cartaz retrô, tipografia de grande escala, cores chapadas e ilustração autoral.
---

# Sites com linguagem de cartaz retrô

Construa a primeira tela em torno de uma frase que caiba num cartaz e de uma imagem que acrescente sentido a ela. Faça a página responder, nesta ordem, o que está em oferta, por que vale a pena e como agir. Adapte a implementação à tecnologia e aos componentes do projeto.

## 1. Encontre um gesto próprio da marca

Leia o conteúdo real, examine a identidade disponível e identifique público, oferta, principal dúvida e ação desejada. Escolha um objeto do universo da marca e um verbo que ele possa representar. Esboce a composição em preto e branco antes de definir a cor.

Num exemplo hipotético de padaria, “Pão quente / às sete.” dá uma função ao desenho de um pão com mostrador de relógio. Um traço de vapor pode sublinhar “sete”. “Ver a fornada” abre a seleção e “Reservar pães” inicia a reserva, se essa função existir. Para uma escola de música, o traço pode virar uma corda vibrando e a imagem pode mostrar dois instrumentos em diálogo. Confirme horários, condições e destinos antes de publicar.

Se uma personagem não combinar com o tom da marca, dirija uma natureza-morta ilustrada ou um objeto em ação. Preserve a relação entre frase, gesto e oferta.

## 2. Distribua as cores por função

Comece com três superfícies e um sinal de foco. Estes valores permitem montar uma primeira versão e medir o efeito de cada troca.

```css
:root {
  --accent: #ffda32;
  --ink: #11110f;
  --paper: #faf8f1;
  --on-accent: var(--ink);
  --on-ink: var(--paper);
  --caption: #595851;
  --answer: #45443f;
  --on-ink-muted: #d3d1c7;
  --placeholder: #635418;
  --focus: #4e46e2;
  --stroke: 2px solid var(--ink);
  --radius-media: clamp(14px, 1.45vw, 24px);
  --radius-action: 100px;
  --shadow-hover: 4px 4px 0 var(--ink);
  --gutter: 6.8vw;
  --section: clamp(68px, 7.6vw, 128px);
  --measure: 1300px;
}
```

1. Aplique `--accent` na abertura e na chamada final, `--paper` na área de leitura e `--ink` no texto, nos contornos e em uma faixa de inversão. Reserve as cores extras para conteúdo, estados e legibilidade.
2. Substitua o acento pela cor de maior reconhecimento da marca. Neste exemplo, tinta sobre amarelo dá **13,80:1**, tinta sobre papel **17,79:1** e papel sobre amarelo só **1,29:1**. Ao escurecer o acento, recalcule `--on-accent`, contornos, links, rótulos e campos. Se o botão escuro desaparecer, use superfície clara e texto escuro nele.
3. Escolha o papel pela temperatura das imagens. Refaça os tons auxiliares em seus fundos reais. Um bom placeholder sobre amarelo pode ficar ilegível em azul. Meça também a mistura final de qualquer transparência.
4. Valide o foco separadamente. O violeta acima rende **4,65:1** sobre o amarelo e **5,99:1** sobre o papel, mas **2,97:1** sobre a tinta. Em áreas escuras, use um anel claro de contraste suficiente. Atualize cor do navegador, ícone e imagem social quando fizerem parte da entrega.

**Exemplo de troca.** Ao mudar apenas o acento para coral `#ff936a`, a tinta ainda rende 8,67:1. Já o placeholder original cai para 3,43:1 e o foco para 2,92:1. Corrija os três tokens juntos. Com este ajuste, o placeholder opaco alcança 5,69:1 e o foco 5,01:1 sobre o coral.

```css
:root[data-palette="coral"] {
  --accent: #ff936a;
  --placeholder: #532913;
  --focus: #35269e;
}
.inverse { --focus: var(--paper); }
```

Use `data-palette="coral"` no elemento raiz para ativar a variação e `.inverse` em faixas de tinta. Vincule as superfícies e os estados aos tokens para que a troca se propague.

## 3. Ajuste a frase como se fosse uma peça impressa

Use uma família sem serifa de desenho expressivo, com pesos intermediários e acentos do idioma. Uma opção é DM Sans variável em WOFF2 local, estilo normal, pesos de 100 a 1000, `font-display: swap` e fontes de reserva `Arial, sans-serif`. Inclua a licença aplicável. Se houver uma fonte de marca, confira suas métricas, pesos e eixos antes de reutilizar estes números.

| Papel | Tamanho de partida | Peso | Entrelinha | Espaçamento entre letras |
|---|---|---:|---:|---|
| Título principal | `clamp(5.2rem, 9.4vw, 8.84rem)` | 790 | .9 | `-.06em` |
| Título de seção | `clamp(2.4rem, 3.95vw, 3.7rem)` | 740 | 1.04 | `-.052em` |
| Subtítulo | `clamp(1.5rem, 2.25vw, 2rem)` | 740 | 1.04 | `-.05em` |
| Apoio da abertura | `clamp(1.125rem, 1.53vw, 1.43rem)` | 480 | 1.39 | `-.029em` |
| Corpo | `1rem` | 460 | 1.45 | `-.025em` |
| Ações | `clamp(1rem, 1.25vw, 1.125rem)` | 660 | 1.2 | `-.027em` |

- Busque duas linhas com peso visual próximo e uma quebra que respeite a fala. Ajuste primeiro a frase, depois a largura e por último o tracking. Examine encontros de letras, acentos e descendentes. Em parágrafos longos, experimente `line-height: 1.52`.
- Se a fonte suportar tamanho óptico, compare `"opsz" 16` no título e `"opsz" 15` nos títulos de seção com a seleção automática. Repita a leitura com a fonte de reserva.
- Marque uma palavra significativa. Prenda um risco SVG ao trecho com `position: relative`. Experimente largura de 102%, altura de `.193em`, topo de 83% e giro de −1°. Deixe espaço até o apoio e confira se o desenho respeita a linha de base. Mantenha a frase como texto selecionável.
- Até 700 px, experimente `clamp(4rem, 20.4vw, 6.6rem)` e `line-height: .935` no título, `clamp(2.1rem, 8vw, 3rem)` nas seções. Encurte ou redistribua títulos que encostem na margem. Ajuste quebras para cada idioma.

## 4. Organize a página por decisões

```css
.wrap {
  width: min(100% - 2 * var(--gutter), var(--measure));
  margin-inline: auto;
}
.hero { display: grid; grid-template-columns: 54% 46%; align-items: center; }
@media (max-width: 1050px) { :root { --gutter: 5.2vw; } }
@media (max-width: 880px) { .hero { grid-template-columns: 56% 44%; } }
@media (max-width: 700px) {
  :root { --gutter: 6vw; --section: 60px; }
  .hero { grid-template-columns: 1fr; gap: 30px; padding-block: 37px 36px; }
}
@media (max-width: 374px) { :root { --gutter: 5vw; } }
```

Use faixas de largura total e alinhe os conteúdos pelo mesmo contêiner. Aplique `padding-block: var(--section)` aos trechos de leitura. Use a sequência abaixo como ponto de partida e remova as seções que não respondem a uma necessidade do visitante.

1. **Reconhecimento.** Marca, poucos destinos e um convite com contorno. Adote o menu compacto antes que os links colidam. Na abertura, mantenha o apoio em cerca de `21em`, ação principal cheia e link secundário. Deixe a imagem ocupar 90% da segunda coluna. No celular, coloque as ações antes dela e centralize a arte em `min(82%, 370px)`.
2. **Evidência.** Mostre produtos, trabalhos, exemplos ou uma demonstração logo depois da promessa. Para uma série visual, use prévias 3:2, duas por linha com vão `clamp(20px, 2.2vw, 34px)` e uma no celular. Deixe nome e contexto abaixo da imagem. Se houver uma só peça, dispense a navegação de galeria.
3. **Explicação.** Inverta a superfície para uma faixa escura. Distribua até três ideias curtas em colunas abertas, com vão de 5% e um pictograma por ideia. Empilhe com vão de 36 px quando a leitura apertar.
4. **Confiança.** Se houver uma história ou processo relevante, dedique 44% à imagem, 9% ao intervalo e o restante ao texto. Use uma segunda pose para mudar de assunto.
5. **Dúvidas e ação.** Divida título e conteúdo em `40% 1fr` com vão de 6%. Use perguntas reais em `details` e `summary`. Retome o acento no fechamento. Apresente o próximo passo, os campos necessários e outro canal de contato quando fizer sentido. Termine com um rodapé curto.

## 5. Desenhe contornos que indiquem função

- Use o traço de 2 px nos limites de faixa, molduras de imagem e controles principais. Reserve 1,5 px para campos sublinhados, opções e divisões de perguntas. Deixe a legenda fora da moldura. Se a separação já for clara pelo espaço, retire a linha.
- Aplique o raio fluido às imagens, 24 px a um diálogo e 20 px ao menu flutuante. Reserve o raio de 100 px para ações e escolhas. Comece os botões com altura mínima de `3.4em`, padding `.75em 1.52em` e vão de `.72em`. Prefira alvos de toque de pelo menos 44 × 44 px.
- Restrinja a sombra sólida ao que se destaca da página, como o menu aberto com `4px 5px 0 var(--ink)` e o botão sob o ponteiro. Evite sombras difusas empilhadas, vidro translúcido e um cartão para cada parágrafo.
- Desenhe setas e sinais em SVG com `currentColor`, pontas e junções curvas e espessura coerente. Uma seta vertical sugere deslocamento na página. Uma diagonal pode acompanhar uma ação. Dê um nome acessível a cada botão só de ícone.

## 6. Dirija uma ilustração original

Defina uma silhueta reconhecível, dois detalhes permanentes do objeto e uma ação por cena. Para personagens, experimente desenho publicitário retrô, membros flexíveis, expressão legível, contorno externo firme e linhas internas finas. Use retícula localizada para modelar o volume. Deixe áreas de cor chapada descansarem entre texturas.

**Prompt adaptável para desenho ou geração**

> Ilustração original de cartaz em formato quadrado. Transforme [objeto da oferta] em personagem em três quartos, preservando [dois detalhes reconhecíveis]. Mostre [gesto ligado ao verbo da frase] em uma silhueta clara, com [expressão]. Contorno grosso em [tinta], áreas sólidas em [papel], retícula discreta só na lateral em sombra. Apoio no chão por uma elipse achatada. Figura completa com respiro em volta dos gestos. Fundo transparente, sem texto, logotipos, moldura, cenário ou iluminação 3D.

Para a segunda cena, use a primeira imagem aprovada como referência. Preserve proporções, linha, paleta e expressão característica. Mude o enquadramento para 3:2 e peça um gesto novo ligado à seção. Por exemplo, a figura pode atravessar a borda de uma janela, abrir uma embalagem ou mostrar uma etapa do trabalho.

Confira a silhueta em miniatura e os encaixes em tamanho grande. Teste o recorte sobre as superfícies finais. Exporte WebP com alfa ou SVG quando a arte for vetorial. Desenhe brilhos, riscos e setas independentes no HTML para reposicioná-los em telas pequenas. Marque ornamentos com `aria-hidden="true"` e imagens decorativas com `alt=""`. Descreva a informação exclusiva de cada imagem de conteúdo.

## 7. Use microinterações breves e respeite o movimento reduzido

```css
:focus-visible { outline: 3px solid var(--focus); outline-offset: 5px; }
.cta {
  background: var(--ink);
  color: var(--on-ink);
  border: var(--stroke);
  border-radius: var(--radius-action);
  transition: transform .2s, box-shadow .2s, background-color .2s, color .2s;
}
@media (hover: hover) {
  .cta:hover {
    background: var(--paper);
    color: var(--ink);
    transform: translate(-2px, -2px);
    box-shadow: var(--shadow-hover);
  }
}
@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto; }
  *, *::before, *::after { transition: none !important; animation: none !important; }
  .cta:hover { transform: none; }
}
```

- Selecione poucos efeitos. Uma linha de 1,5 px pode crescer sob o link em .25s. Um “+” pode girar 45° quando a pergunta abrir. Um asterisco pode girar 90° em .55s. Se a personagem pedir movimento, faça um só salto de .52s com `ease-out`, subindo 3% e girando −4° aos 40%, voltando ao chão com 1° aos 75% e terminando em repouso.
- Ao integrar a um site existente, limite as regras de movimento aos elementos sob seu controle e preserve o funcionamento de componentes que dependam de eventos de transição. Com redução de movimento, mantenha os estados legíveis de imediato e retire deslocamentos decorativos.
- Para uma galeria, comece com uma grade legível sem script. Só ative controles com itens suficientes. Combine rolagem local com `scroll-snap`, toque, setas, foco e anúncio dos itens visíveis. Meça o passo entre dois itens, incluindo o vão. Consulte a preferência também no JavaScript ao mover a lista.

```js
const motion = window.matchMedia("(prefers-reduced-motion: reduce)");
function mostrarItem(lista, destino) {
  lista.scrollTo({ left: destino, behavior: motion.matches ? "instant" : "smooth" });
}
```

- No menu, sincronize `aria-expanded`, rótulo, visibilidade e foco. Permita Escape e retorno ao acionador. Em um diálogo, use título acessível, fechamento visível e restauração do foco. Em formulários, preserve rótulos, validação e feedback em `role="status"`. Aplique o hover de uma escolha desmarcada apenas a `input:not(:checked)` e seu rótulo visual.

## 8. Escreva para a próxima decisão

Use a frase curta para criar interesse e o apoio para explicar entrega, público e condição relevante. Escolha uma voz compatível com quem presta o serviço. Nomeie ações pelo resultado real, como “Ver horários”, “Escolher tamanho” ou “Preparar mensagem”. Explique o que acontece depois, inclusive quando a pessoa precisa concluir a ação em outro aplicativo.

**Antipadrões.** Elimine promessas intercambiáveis, depoimentos inventados, contadores sem fonte e selos sem contexto. Identifique estudos conceituais. Evite repetir a mesma grade em todas as seções, cobrir o fundo com ruído, aplicar gradientes por hábito ou animar a página inteira na entrada. Cubra a marca por um instante. Se qualquer concorrente pudesse assinar a peça, volte à frase e ao objeto escolhido.

## 9. Verifique a entrega

- [ ] **Contraste.** Meça texto comum a partir de 4,5:1, texto grande (18 pt ou 14 pt em negrito) a partir de 3:1 e limites e indicadores essenciais a partir de 3:1. Confira foco, seleção, placeholder, hover, erro e estados simultâneos. Considere o fundo composto sob transparências.
- [ ] **Composição.** Compare desktop e celular de **390 × 844 CSS px**. Verifique o título com a fonte real e de reserva, o risco, a arte inteira, as ações e a ordem de leitura. Repita a 320 px, nos limites de quebra e com zoom de 200%.
- [ ] **Sem rolagem horizontal da página.** Teste `document.documentElement.scrollWidth <= document.documentElement.clientWidth` com o menu aberto e fechado. Restrinja a rolagem horizontal intencional à galeria. Corrija o elemento excedente antes de considerar qualquer recorte.
- [ ] **Interação.** Percorra a página com Tab nos dois sentidos, Enter, Espaço, setas, Escape e toque. Verifique foco visível, diálogos, escolhas marcadas, erros e recuperação. Confira a navegação com movimento reduzido e o acesso ao conteúdo essencial sem JavaScript.
- [ ] **Console limpo.** Recarregue, navegue e acione os componentes com o console e a rede abertos. Corrija erros, avisos relevantes, recursos ausentes, links quebrados e fontes que não carregam.
- [ ] **Desempenho.** Declare largura e altura das imagens, comprima as artes, forneça variantes responsivas quando úteis e evite carregar tardiamente a imagem principal. Adie imagens distantes da primeira tela. Teste em rede móvel simulada e inspecione LCP, CLS e resposta às interações. Compare o antes e o depois de otimizar.
- [ ] **Honestidade da entrega.** Separe o que foi observado em navegador do que foi inferido pelo código. Registre as larguras e os estados realmente conferidos e indique qualquer limitação de teste.
