---
name: referencias-e-efeitos-lp
description: >-
  Use when starting or polishing a landing page and you need to research
  design references (which bases to check, how to log them in a refs table)
  or choose and apply motion effects, transitions and animations (GSAP +
  ScrollTrigger + SplitText, React Bits, chatcn, motion) the way the mwllo
  studio did on recent LPs, including copy-ready effect recipes, licenses,
  reduced-motion and performance rules.
---

# Referências e efeitos para LP (mwllo)

Como pesquisar referências para uma landing page e como usar efeitos, transições e animações do jeito que já fizemos nas últimas LPs. Esta skill **compila**; não substitui:

- `landing-page-design`: oferta, estrutura, copy, tokens. Trava tipo e offer **antes** de abrir qualquer referência.
- `lp-motion-gsap`: coreografias genéricas com GSAP + ScrollTrigger e regras de reduced-motion.
- `microinteracoes-chatcn`: as 30 microinterações Free do chatcn.

Princípio: referência dá **padrão**, nunca pixel. Uma ou duas armas fortes valem mais que dez fades fracos.

## Quando usar

- Começar uma LP e precisar de um garimpo de referências com rastro (de onde veio cada ideia).
- Escolher que lib de efeito entra no projeto (React Bits, GSAP, motion, chatcn…) e como encaixar em site estático ou em React.
- Reproduzir uma receita já aprovada (reveal halftone, título por linhas, contagem de números, spotlight, FAQ suave…).

## Quando NÃO usar

- Para copiar uma LP de terceiros. Extraia o padrão, reescreva.
- Para decidir copy, preço ou estrutura da página (isso é `landing-page-design`).

---

# Parte 1 — Pesquisa de referências

## 1.1 Método (o que fizemos na LP Pítia)

1. **Trave o brief primeiro**: tipo de página, offer, público, tom, tipografia candidata. Sem isso o garimpo vira moodboard solto.
2. **Bases do Kauã primeiro** (tabela 1.2). Busque pelo **estilo ou técnica** do brief (ex.: "halftone", "editorial", "link in bio"), não pelo nicho.
3. **Internet aberta depois** (1.3), só para o que as bases não cobriram. Registre na tabela qual base falhou.
4. **5 a 7 referências**, incluindo **pelo menos uma de técnica** (artigo ou demo que ensina o efeito) e uma de composição (página inteira).
5. **Tabela de refs** com as colunas `# | referência (nome + link) | base | o que pegamos`. A coluna "o que pegamos" é um **padrão** em uma frase ("raio do ponto cresce com o progresso"), não "ficou bonito".
6. Se uma base falhar (bloqueio, login, sem resultado), diga isso na primeira linha da tabela. Não invente referência para preencher.
7. Só então desenhe. Cada efeito da página deve poder apontar para uma linha da tabela ou para uma receita da Parte 3.

Exemplo de linhas reais (LP halftone de um produto fictício de IA):

| # | Referência | Base | O que pegamos |
|---|---|---|---|
| 1 | The Sugar Coated Cult, hero halftone animado | Awwwards | Hero que "imprime" na abertura; tipografia tamanho pôster |
| 2 | SYBIOSME, halftone hero reveal | Awwwards | Reveal por pontos e transição contínua hero → planos |
| 3 | Granola | TastefulKit | Serif editorial enorme; demo do produto no meio da página em vez de buzzword |
| 4 | Snowglobe (Guardrails AI) | Ebaq Design (blog) | Halftone repetido como sistema visual único |
| 5 | Risograph Print | UI Lingo | Duas tintas; misregistro de 3 a 5 px que "entra no registro" no hover |
| 6 (técnica) | Canvas image reveal (GODRICH) e "Shades of Halftone" (Maxime Heckel) | blogs técnicos | Receita do canvas 2D: grade de pontos cujo raio cresce → máscara de revelação |

Links dessas referências: [Sugar Coated Cult](https://www.awwwards.com/sites/the-sugar-coated-cult), [SYBIOSME](https://www.awwwards.com/inspiration/sybiosme-halftone-hero-reveal-sybiosme), [Granola](https://www.granola.ai/), [Snowglobe](https://guardrailsai.com/snowglobe), [Risograph Print](https://uilingo.dev/styles/risograph-print/), [canvas reveal](https://godrichstory.com/en/posts/canvas-image-reveal-transition/), [Shades of Halftone](https://blog.maximeheckel.com/posts/shades-of-halftone/).

## 1.2 Bases do Kauã (consulte primeiro)

Todas conferidas no ar. Agrupadas por finalidade:

**Páginas inteiras e hero**

| Base | URL | Serve para |
|---|---|---|
| motionsites.ai | https://motionsites.ai | Base do próprio mwllo.dev. Heros e páginas com movimento; muitos têm o **prompt de construção gratuito** (`?prompt=<nome>`) que serve de especificação. Filtro por categoria (`?category=portfolio`, `?category=creative`). |
| land-book | https://land-book.com | Galeria de LPs por categoria e estilo. |
| lapa.ninja | https://www.lapa.ninja | Galeria de LPs, com categorias (ex.: `/category/typography/`). |
| minimal.gallery | https://minimal.gallery | Sites minimalistas, filtro por tag (ex.: `/tag/personal/`, `/tag/type-foundry/`). Bom para tipografia grande e respiro. |

**Seções (navbar, footer)**

| Base | URL | Serve para |
|---|---|---|
| navbar.gallery | https://www.navbar.gallery | Navegação: padrões de menu, mobile, estados (ex.: `?category=minimal`). |
| footer.design | https://www.footer.design | Rodapés, com estilos (ex.: `/styles/typographic`). |

**Componentes e vocabulário de interação**

| Base | URL | Serve para |
|---|---|---|
| 21st.dev | https://21st.dev | Componentes da comunidade, busca por efeito (`/community/components/s/hover`, `/s/magnetic`, `/s/text-roll`, `/s/sticker-footer`, `/s/clip-path`, `/s/cursor`). Bom vocabulário de hover. |
| Cult UI | https://www.cult-ui.com | Componentes React/shadcn com efeito (ex.: `halo-card`, `border-beam-card`, `fluted-glass`, `folded-card`, `text-animate`, `typewriter`). Referência de padrão; reimplementamos o que usamos. |

**Estilo, cor, fonte**

| Base | URL | Serve para |
|---|---|---|
| Refero Styles | https://styles.refero.design | Estilos de UI por referência (o site principal é https://refero.design). A busca de resultados pode exigir login. |
| Shader Gradient | https://shadergradient.co | Gradientes com grão animado. Usamos só como referência de look, refeito em canvas/CSS leve. |
| Coolors, Realtime Colors | https://coolors.co · https://www.realtimecolors.com | Paleta e teste de paleta em página real. |
| Google Fonts, FontPair | https://fonts.google.com · https://www.fontpair.co | Fonte e par tipográfico. |

Limitações reais, anote no registro de refs quando acontecer:

- land-book e lapa.ninja **bloquearam navegador headless** (desafio do Cloudflare) no garimpo do linktree: sem print automático. Abra no navegador de verdade ou aceite a referência só por link.
- Refero: a busca por resultado pede login.
- motionsites.ai foi forte em template e prompt, fraco para estilos específicos (não achou halftone).

## 1.3 Fontes abertas (quando as bases não cobrem)

| Fonte | URL | Serve para |
|---|---|---|
| Awwwards | https://www.awwwards.com | Sites premiados e a seção `inspiration` com **elementos isolados** (ex.: hero halftone). Bom para efeito específico. |
| TastefulKit | https://tastefulkit.com | Inspiração de landing pages com análise de design por página (tipografia, cor, estrutura). |
| Taste Vault | https://ai-taste-vault.vercel.app | Biblioteca de referências de design com o **prompt para reconstruir** cada uma (ex.: um hero de IA com busto halftone). |
| UI Lingo | https://uilingo.dev | Vocabulário de **estilos de UI** com demos (ex.: risograph-print) e prompt para handoff. |
| Blogs de técnica | ex.: https://blog.maximeheckel.com | Receita de implementação de um efeito (shader, canvas). Use como referência de técnica. |

O Godly aparece no registro de uma pesquisa, mas o domínio redireciona para outro endereço e deu erro na conferência: **não conte com ele** sem abrir no navegador.

## 1.4 Armadilhas

- Referência é inspiração. Nunca copie código, copy, imagem ou marca. Os prompts do motionsites.ai são especificação de ponto de partida; o resultado precisa ser reescrito para o brief.
- Não use referência para justificar efeito gratuito. Se não cabe na história da página, corte.
- Registre o link e a data. Referência some.

---

# Parte 2 — Libs de efeito que mais usamos

| Lib | Onde | Quando entra |
|---|---|---|
| **GSAP** + ScrollTrigger + SplitText | Padrão em site estático (esbuild/Vite) e em Astro | Quase toda LP: hero, scrub, pin, títulos por linha, stagger |
| **React Bits** | Ilhas React no Astro; ports em JS puro em site estático | Efeitos prontos de texto e cartão (SplitText, ScrollReveal, SpotlightCard, Magnet, CountUp, DecryptedText) |
| **chatcn** | Projetos React + shadcn, produtos de IA | Estados de chat e feedback (copiar, enviar, upload); veja `microinteracoes-chatcn` |
| **shadcn/ui** | Apps React | Base de componentes; chatcn e React Bits (via registry) se encaixam nele |
| **motion** (`motion/react`) | Versões React do mwllo.dev | Entradas e scroll em React puro (`useScroll`, `useTransform`, `useInView`, `useSpring`, `MotionConfig`) |
| **Three.js** (+ R3F, drei, postprocessing) | Só quando o brief pede 3D | Cena 3D; pesado, justifique |
| Cult UI, 21st.dev | Referência primeiro | Copiar padrão, reimplementar o que entrar |

Não usamos **Lenis**: na LP de Renascimento optamos por rolagem nativa (foco, histórico, menu e diálogos ficam intactos).

## 2.1 GSAP + ScrollTrigger + SplitText

- **Licença**: o site oficial anuncia que o GSAP agora é gratuito para todos (licença padrão em https://gsap.com/standard-license). Confira lá antes de produto que revenda a própria ferramenta.
- **Como**: pacote npm `gsap`; `import { SplitText } from "gsap/SplitText"` e `registerPlugin`. Não existe MCP do GSAP: use as skills `gsap-core`, `gsap-timeline`, `gsap-scrolltrigger`, `gsap-plugins`, `gsap-utils`, `gsap-performance`.
- **Estático vs React**: estático, importe direto e use `gsap.matchMedia()`. Em React/Astro com ilhas, `@gsap/react` (`useGSAP`) e nunca dois donos para o mesmo `transform`.
- **Armadilhas**: espere `document.fonts.ready` antes de SplitText e ScrollTrigger (com teto, ex.: 1,5 s); `ScrollTrigger.refresh` após imagens; alvo inexistente gera aviso no console (feche o QA com console limpo); não esconda conteúdo por CSS esperando o JS (falha de animação não pode deixar a página em branco).

## 2.2 React Bits

Site: https://reactbits.dev. Componentes de efeito de texto, cartão, fundo e cursor.

**Licença: MIT + Commons Clause (© David Haz).** Pode usar em site, app ou produto, inclusive comercial e pago. **Não pode vender, sublicenciar ou redistribuir os componentes sozinhos, em pacote ou portados**; vale também para as ferramentas do site (Background Studio, Texture Lab, etc.) e os exports dessas ferramentas não podem ser revendidos sozinhos (pack de texturas, fundos, templates). Consequências para nós:

- Mantenha o comentário de crédito no topo de cada arquivo copiado e uma cópia do `LICENSE.md` ao lado.
- **Esta skill não contém código do React Bits** (o repo é público). Ports para JS puro ficam só no repo do site que os usa; nunca publique como skill, template ou pacote.

**Como instalar** (registry shadcn, 4 variantes por componente: `-JS-CSS`, `-TS-CSS`, `-JS-TW`, `-TS-TW`, todas conferidas no ar para os componentes que usamos):

- URL: `https://reactbits.dev/r/<Nome>-<Variante>.json`. Ex.: `SpotlightCard-TS-CSS`.
- Projeto **sem Tailwind**: use `JS-CSS` ou `TS-CSS`. Não adicione Tailwind só para isso.
- Preferimos **baixar o JSON e copiar os arquivos** para uma pasta de componentes (em vez de `npx shadcn add <url>`), para a CLI não criar `components.json` e aliases num projeto que não tinha.

**Como usamos**

| Componente | Onde já usamos | Uso |
|---|---|---|
| SplitText | H1 do hero numa LP Astro | Entrada por palavras, uma vez |
| ScrollReveal | Manifesto da mesma LP | Palavras acendem com a rolagem, sem pin |
| SpotlightCard | LP Astro e portfólio | Luz que segue o ponteiro/foco, cor da marca, discreta |
| Magnet | CTAs da LP Astro | Convite sutil ao clique, só desktop |
| CountUp | Portfólio do Kauã | Métricas já publicadas contam de 0 ao valor, uma vez |
| DecryptedText | Portfólio do Kauã | Linha de cargo do hero revelada da esquerda para a direita, uma vez |

- **Astro**: ilhas React com `client:visible` ou `client:idle`. O hook de reduced-motion devolve `true` no servidor, então o HTML inicial é sempre a versão estática.
- **Site estático (esbuild/Vite sem React)**: **port em JS puro** do componente, sem React nem Motion. Preservamos parâmetros e curva da fonte (ex.: CountUp 0,9 s com a curva `cubic-bezier(.33,1,.68,1)`; SpotlightCard raio 240 px e suavização exponencial). Um coordenador único (IntersectionObserver) decide quando cada efeito roda.
- **Pitfalls**: `react-dom` pesou mais da metade do JS da LP (~215 kB, ~67 kB gz num total de ~129 kB gz); se pesar, Magnet e SpotlightCard viram CSS/GSAP puro. Sem `visibility:hidden` inline no HTML do servidor (o texto precisa existir sem JS). Efeito de texto: mantenha o texto final em `.sr-only` ou no próprio nó para leitor de tela. Não aplique tween do GSAP no mesmo nó de uma ilha que já mexe em `transform`.

## 2.3 chatcn e shadcn

- `microinteracoes-chatcn`: 30 Free (Pro é pago, ver regras). Só para React + shadcn; em site estático recrie o padrão com GSAP.
- shadcn/ui é a base dos apps React; chatcn e React Bits usam o formato de registry dele.

## 2.4 motion (`motion/react`)

Nas versões React do mwllo.dev usamos `motion` v12: `MotionConfig` na raiz (reduced-motion global), `useScroll` + `useTransform` para progresso de rolagem, `useInView`, `useSpring`. Em site estático com GSAP, não misture: um motor por página.

## 2.5 Three.js

Só com brief que peça 3D (ex.: simulador de ambiente). Stack: `three` + `@react-three/fiber` + `@react-three/drei` (+ `@react-three/postprocessing`). Pesado: carregue sob demanda, forneça poster estático e desligue em reduced-motion/dispositivo fraco.

---

# Parte 3 — Receitas que já usamos (nossos códigos)

Fonte: LP "Pítia" (produto fictício de IA, halftone, repo privado `lp-halftone-ia`, `src/js/main.js` e `src/js/halftone-reveal.js`) e o portfólio do Kauã (`src/scripts/effects/`). Parâmetros reais; adapte ao brief.

Estrutura-base de todas: **HTML já com o estado final**; o JS só anima de fora para dentro, dentro de `gsap.matchMedia()`.

```js
const mm = gsap.matchMedia();
mm.add({
  motion: "(prefers-reduced-motion: no-preference)",
  desktop: "(min-width: 900px)",
  tall: "(min-height: 700px)",
  fine: "(pointer: fine)",
}, (ctx) => {
  const { motion, desktop, fine } = ctx.conditions;
  if (!motion) return;          // reduced-motion: estado final estático
  // ...receitas; devolva uma função de limpeza
});
```

## R1. Reveal halftone em canvas (hero e seção)

- **O quê**: a imagem "imprime" por uma grade de pontos cujo raio cresce de 0 a cobrir a célula; a onda anda da direita-baixo para a esquerda-cima. Referência de técnica: os dois blogs da tabela 1.1.
- **Como**: classe `HalftoneReveal(canvas, img, { cell: 14, spread })`. Desenha círculos num path, depois `source-in` e `drawImage` (reproduz `object-fit: cover` e `object-position` do `<img>`). **Sem loop próprio**: só redesenha quando `draw(p)` é chamado.
- **Ligação**: um objeto proxy `{ p: 0 }` animado por GSAP com `onUpdate: () => reveal.draw(proxy.p)`. No hero: 1,7 s desktop / 1,1 s mobile, `power1.inOut`. Na seção: `scrub` ligado ao scroll (versão pin: gatilho próprio, curva `t ** 1.7`).
- **Cuidados**: leituras antes de escritas no `measure()` (sem layout thrash); `ResizeObserver` para redesenhar; DPR limitado a 2; quando `p >= 0.999` troque o canvas pela `<img>` (classe `is-printed`).
- **Reduced-motion**: imagem final estática, canvas escondido.

## R2. Título por linhas atrás de máscara (SplitText)

`SplitText.create(title, { type: "lines", mask: "lines", linesClass: "line" })` e `fromTo(split.lines, { yPercent: 105 }, { yPercent: 0, duration: 0.95 (0,7 mobile), ease: "power4.out", stagger: 0.06 })`. `onComplete: () => split.revert()` devolve o DOM original. Cuidado com descendentes cortados (o "g" de última linha): dê folga à máscara em vez de `overflow: hidden` no próprio título.

## R3. Hero em timeline única

Uma timeline `defaults: { ease: "power3.out" }`: imagem (R1) em 0 s, rótulo em 0,05 s, título em 0,12 s, subtítulo em 0,6 s e CTAs em 0,85 s (desktop; mais cedo no mobile). **CTAs só com opacity/y**, clicáveis desde o primeiro frame. O estado inicial escondido vive num `@media (prefers-reduced-motion: no-preference)` com a classe `.js` no `<html>`; sem JS ou com reduced-motion a página já nasce no estado final. Se a animação falhar, remova a classe `js` (falha de motion nunca esconde conteúdo).

## R4. Demo de chat com digitação e chips

Timeline pausada, disparada por `ScrollTrigger.create({ start: "top 70%", once: true })`: pergunta entra (opacity/y), três pontos "digitando" saltam (`y: -4`, `yoyo`, `repeat: 3`, `stagger: 0.1`), a resposta acende **palavra por palavra** (SplitText `words`, `stagger: 0.05`, `ease: "none"`) e os chips de fonte entram com `back.out(2.2)`. Fim: `split.revert()` e `clearProps`. Hover/foco no chip acende o trecho correspondente (rótulo = fonte citada).

## R5. FAQ com altura animada

`<details>/<summary>` nativo (funciona sem JS). Intercepte o clique: abrir = `fromTo(answer, { height: 0 }, { height: "auto", duration: 0.45, ease: "power2.out", clearProps: "height" })`; fechar = `to(height: 0, 0.35, "power2.in")` e só então `details.open = false`. Use `overwrite: true` para cliques rápidos.

## R6. CTA magnético com `quickTo`

```js
const xTo = gsap.quickTo(el, "x", { duration: 0.45, ease: "power3.out" });
const yTo = gsap.quickTo(el, "y", { duration: 0.45, ease: "power3.out" });
el.addEventListener("pointermove", (e) => {
  const r = el.getBoundingClientRect();
  xTo((e.clientX - (r.left + r.width / 2)) * 0.3);
  yTo((e.clientY - (r.top + r.height / 2)) * 0.4);
});
el.addEventListener("pointerleave", () => { xTo(0); yTo(0); });
```

Só dentro de `desktop && fine`; só no CTA primário; remova os listeners na limpeza.

## R7. Cabeçalho que some ao descer e volta ao subir (desktop)

`ScrollTrigger.create({ start: 300, end: "max", onUpdate: (self) => show(self.direction === -1), onLeaveBack: () => show(true) })` com `show(on) = gsap.to(header, { yPercent: on ? 0 : -100, duration: 0.3, ease: "power2.out", overwrite: "auto" })`. Volte a mostrar em `focusin` (teclado nunca perde o menu).

## R8. Cortina de pontos entre seções (variável CSS `--p` com scrub)

Um bloco `.curtain` com 6 camadas de `radial-gradient` (uma por fileira) cujo raio vem de `--r0..--r5 = clamp(0, calc(var(--p) * 13px - …), 12px)`. O GSAP só anima a variável: `gsap.fromTo(el, { "--p": 0.1 }, { "--p": 1, ease: "none", scrollTrigger: { trigger: el, start: "top bottom", end: "bottom 50%", scrub: true } })`. Padrão geral: **JS anima uma custom property, CSS desenha**. `--p: 1` como valor padrão = estado final sem JS.

## R9. Citação que acende palavra por palavra com o scroll

`SplitText type "words"` + `fromTo(words, { opacity: 0.2 }, { opacity: 1, ease: "none", stagger: 0.1, scrollTrigger: { trigger: quote, start: "top 80%", end: "bottom 40%", scrub: true } })`. Opacidade inicial 0,2 (legível, não some). Sem pin.

## R10. Seção fixa (pin) com passos que acendem

Só `desktop && tall`: `scrollTrigger: { pin: true, end: "+=85%", scrub: 0.6, invalidateOnRefresh: true }` e passos que trocam `is-lit` por marcas de progresso (0,3 / 0,55 / 0,8). No mobile ou tela baixa: sem pin, `ScrollTrigger.batch` com `once: true` e `stagger: 0.12`.

## R11. Cards em lote e parallax leve

`ScrollTrigger.batch(cards, { start: "top 90%", once: true, onEnter: batch => gsap.to(batch, { opacity: 1, yPercent: 0, stagger: 0.09, duration: 0.7, ease: "power3.out", clearProps: "opacity,transform" }) })`. **Só esconda cards que ainda estão abaixo da dobra**, para o `matchMedia` poder reexecutar sem sumir com o que já foi visto. Parallax em imagem grande: 3 a 5% de `yPercent` com `scrub: true`, só desktop.

## R12. Pontos que reagem ao cursor (hero, desktop)

Canvas com grade de pontos (passo 18 px, raio base 0,9 px, máximo 4,6 px, influência 140 px). Só desenha quando algo muda (um `draw` por frame via `gsap.ticker`) e solta os listeners quando o hero sai da tela. Só `desktop && fine`.

## R13. Efeitos de React Bits em JS puro (portfólio)

Coordenador único com `IntersectionObserver` (`threshold: 0.1`): cada efeito só cria a camada visual quando visível, **pausa** fora da tela, em aba oculta e enquanto a abertura da página toca, e **termina** no estado final se `prefers-reduced-motion`.

- **CountUp**: `data-count-up="<valor>"`; 0 → valor em 0,9 s com `easeOut`, formatação `Intl.NumberFormat("pt-BR")`; o HTML já contém o número final (prefixos e unidades intactos); camada animada com `aria-hidden`.
- **DecryptedText**: linha curta de cargo, revelada uma vez da esquerda para a direita em ~0,76 s com caracteres do próprio texto; roda depois da abertura e ao entrar na tela.
- **SpotlightCard**: luz radial de 240 px que se move por `transform: translate3d`, com suavização exponencial; só com `pointer: fine`; cor suave da marca, sem brilho de borda nem grão.

---

# Regras

**Reduced motion** (obrigatório): `prefers-reduced-motion: reduce` = estado final estático, sem pin, parallax, magnetic, cursor ou spotlight, e sem `transform` inline sobrando (confira no DOM). Reaja também a mudança da preferência em runtime (`matchMedia` + `change`).

**Performance**: anime `transform` e `opacity` (e `filter` leve só se necessário); nunca `width/height/top/left` (a exceção controlada é a altura do FAQ, com `clearProps`). Sem listener de scroll cru: ScrollTrigger ou IntersectionObserver. Poucos ScrollTriggers; limpe tudo no retorno do `matchMedia`. Imagens com dimensões, lazy abaixo da dobra, hero com prioridade. Blur animado pesado fora do mobile.

**Acessibilidade e toque**: alvo de toque mínimo 44 × 44 px; foco visível; efeito nunca é a única forma de ver o conteúdo; CTA clicável desde o primeiro frame; menu que fecha com `Esc` e devolve o foco.

**Conteúdo e gosto**: foto real (ou imagem gerada com a `codex-image`) em alta resolução, sem upscale; nenhum selo, badge, número ou ornamento inventado; em conquista, destaque de verdade (foto, animação, transições) em vez de um cartão pequeno ou uma linha. Surpreenda com efeito de verdade ligado à história da página, não com enfeite.

**Licenças e dinheiro**: confira a licença antes de copiar (React Bits tem Commons Clause, GSAP tem licença padrão). **Nunca contrate lib, componente ou plano Pro (ex.: os 65 itens pagos do chatcn) sem OK explícito do usuário**; use só o que é gratuito.

**Stack**: não troque GSAP por CSS ou outra lib sem perguntar. Um motor de animação por nó/elemento.

# Checklist antes de mostrar

- [ ] Tabela de refs com 5 a 7 itens (1 de técnica) e "o que pegamos" como padrão
- [ ] Cada efeito aponta para uma referência ou receita; nenhum é gratuito
- [ ] Reduced-motion testado (HTML final sem JS também)
- [ ] Mobile 390 px sem jank nem scroll horizontal; console sem erro
- [ ] Licenças e créditos dos componentes copiados no lugar
- [ ] QA: rodar `scripts/qa-preview <url>` (script deste repo: prints desktop + mobile, erros de console e checklist) no link de preview, depois da `qa-antes-de-preview-mwllo`
