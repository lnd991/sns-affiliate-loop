---
layout: post
title: "Truques para especificar a composição na geração de imagens com IA — coloque em palavras o protagonista, a posição e a proporção"
description: "Quando a composição não sai como quer na geração de imagens com IA, organiza a forma de pensar para especificar na ordem: tamanho do protagonista, posição, proporção, ponto de vista, e os elementos a manter."
category: ai
translation_key: iteration-180-ai-image-composition
lang: pt-BR
permalink: /pt-br/2026/12/15/iteration-180-ai-image-composition/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51036.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%A2%E3%83%8B%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

Quando na geração de imagens com IA você sente "o protagonista não está no lugar que pensei" ou "fica enterrado no fundo", a causa nem sempre é só o limite do modelo. O que os documentos oficiais recomendam em comum é escrever a composição não como palavras de atmosfera, mas separada em informação concreta: protagonista, posição, proporção e ponto de vista. Para quem usa imagens no trabalho e na produção de materiais, organizamos a ordem da especificação.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="A especificação da composição avança na ordem: uso e proporção, protagonista e posição, ponto de vista e luz, e correção">
<defs><marker id="arr180" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="85" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Uso e proporção</text>
<path d="M165 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="215" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="290" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Protagonista e posição</text>
<path d="M370 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="420" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="495" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Ponto de vista e luz</text>
<path d="M575 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="625" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="700" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Corrigir um por vez</text>
</svg>
<figcaption>Decida a proporção, escreva o protagonista e a posição, arrume o ponto de vista por último e corrija com uma mudança por vez.</figcaption>
</figure>

## A composição se escreve dividida em "protagonista, posição, proporção"

O guia de prompts de geração de imagens da OpenAI recomenda primeiro decidir a imagem necessária e descrever o objeto, a composição, o estilo e as restrições. Pedidos complexos ficam mais legíveis se você puser títulos como "cena, objeto, detalhes, restrições".

| Elemento | O que escrever de concreto | Exemplo |
| --- | --- | --- |
| Protagonista | O quê, de que tamanho na tela | Notebook no centro da mesa, cerca de 1/3 da tela |
| Posição | O quê, onde | Pessoa à direita, janela ao fundo à esquerda |
| Proporção | Proporção da saída | Horizontal 16:9 |
| Ponto de vista | Altura, distância, lente | Na altura dos olhos, aproximação equivalente a 50 mm |
| Restrições | O que não quer incluir | Sem letras ou logos desnecessários |

## Decida primeiro a proporção da tela

Antes de pensar a composição, decida a proporção da saída. No guia do Imagen do Google Cloud, são explicados 5 tipos: quadrado (1:1, padrão), 4:3, 3:4, 16:9 e 9:16. O Midjourney especifica com `--ar`, e a API da OpenAI com `size` (1024x1024, 1536x1024, 1024x1536 etc.). O tamanho personalizado é múltiplo de 16 nos dois lados, com proporção de 1:3 até 3:1.

Se a proporção muda, muda o alcance que entra. Se empurrar uma composição horizontal em um formato vertical, os elementos se cortam na borda ou o protagonista fica pequeno. Como o lugar da especificação difere por ferramenta, confirme antes.

## Use as palavras de câmera como pista da "aparência"

Palavras como "vista de cima", "ângulo baixo", "lente macro" ajudam a comunicar a composição. No guia do Imagen, estão organizados como itens: a proximidade da câmera (perto ou longe), a posição (de cima ou de baixo), a lente (35 mm, 50 mm, olho de peixe, grande angular, macro) e a iluminação.

Porém, o guia da OpenAI trata as especificações de câmera como "pista da aparência" e não garante simulação física precisa. Em vez dos números, pensar se é perto ou longe, posição alta ou baixa torna o uso mais fácil.

## Especifique até a direção, o olhar e os membros do protagonista

Ao colocar pessoa ou objeto, escreva não só a posição, mas a relação de tamanho, o olhar e a forma de interagir com os objetos. Nos exemplos do guia da OpenAI, a pose e a ação se concretizam como "incluir o corpo inteiro, mostrando até os pés", "olhando para baixo um livro aberto", "segurando o volante naturalmente".

Só "café sobre a mesa" não decide nem o tamanho nem a direção da xícara. Só somar "xícara branca na mesa da frente, alça à direita, caderno aberto ao fundo" reduz a ambiguidade da posição.

## Ao corrigir, um por vez, e escreva o que manter

Do resultado gerado, não tente decidir de uma vez; use a imagem anterior como entrada e repita as correções. O guia da OpenAI recomenda pedir só uma mudança por vez e reescrever a cada vez os detalhes que quer manter. Liste os elementos a manter, como rosto, posição e iluminação, e deixe claro "só X muda".

Para o elemento a evitar, o truque é escrever o que não quer ver tal como é, em vez de comandos de negação. No guia do Imagen, são recomendadas descrições diretas como "parede, moldura", e está explicado que se deve evitar o tom imperativo como "sem parede" ou "não mostre a parede".

## A revisão quando mesmo assim desmorona

O guia da OpenAI cita como limites do modelo: é difícil colocar os elementos com precisão em composições sensíveis ao layout, e ainda é fraco subir a posição e a legibilidade das letras. Revisando na ordem a seguir, fica mais fácil separar.

- Se a proporção e a composição não estão em contradição (não empurrou uma cena horizontal em proporção vertical?)
- Se não está ambicioso nos elementos (não colocou protagonista, figurantes, fundo e letras de uma vez?)
- Se as palavras de posição não são ambíguas (trocar "à direita" por "1/3 direito da tela")
- Se as letras e logos não podem ser sobrepostos na edição posterior à geração

O básico do prompt do dia a dia está nos [6 pontos a confirmar antes de escrever o prompt para a IA](/sns-affiliate-loop/pt-br/2026/12/12/ai-prompt-basics-checklist/). Os itens de confirmação da geração de imagens no trabalho estão no checklist de usar geração de imagens com IA no trabalho; para direitos e segurança, também ajuda o [checklist de segurança antes de criar imagens com IA](/sns-affiliate-loop/pt-br/2026/12/12/ai-image-generation-safety-checklist/).

## Resumo

- A composição se escreve dividida em protagonista, posição, proporção, ponto de vista e restrições
- Decida primeiro a proporção e faça uma composição sem contradição com o alcance que entra
- Ao corrigir, uma mudança por vez, e indique os elementos que quer manter

## Referências

- OpenAI, «Image prompting»: [Página](https://developers.openai.com/api/docs/guides/image-prompting) (verificado em: 2026-12-15)
- Google Cloud, «Imagen prompt guide»: [Página](https://cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide) (verificado em: 2026-12-15)
- Midjourney, «Parameter List»: [Página](https://docs.midjourney.com/hc/en-us/articles/32859204029709-Parameters) (verificado em: 2026-12-15)
- OpenAI, «Image generation»: [Página](https://platform.openai.com/docs/guides/image-generation) (verificado em: 2026-12-15)
