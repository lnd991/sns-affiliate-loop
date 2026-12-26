---
layout: post
title: "Verificar a saída da tradução por IA — procedimento de avaliação partindo do critério de aprovação e da classificação de erros"
description: "Decide antes quanto admitir da tradução por IA, classifica e conta os erros, e iguala escolha de amostras e forma de registro para comparar sempre nas mesmas condições."
category: ai
translation_key: ai-translation-verify-output
lang: pt-BR
permalink: /pt-br/2026/12/15/ai-translation-verify-output/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52179.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20verify%20output&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

A tradução por IA pode parecer natural e ainda inverter o sentido ou deixar escapar um número. Ao contrário, uma escrita um pouco simples basta se o leitor entende e age corretamente. Então, em vez de "parece boa?", defina antes o critério de aprovação por uso, classifique e conte os erros e crie uma forma de comparar sempre pelo mesmo procedimento.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="A verificação da tradução por IA avança na ordem: definir critério, classificar erros, conferir amostras e registrar para comparar">
<defs><marker id="arr-ai-translation-verify-output" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Definir critério</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-translation-verify-output)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Classificar erros</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-translation-verify-output)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Conferir amostras</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-translation-verify-output)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Registrar e comparar</text>
</svg>
<figcaption>A verificação começa pelo critério; registre os erros contados e as condições e compare com a mesma régua na próxima vez.</figcaption>
</figure>

## Defina antes o critério de "aprovado"

Primeiro, defina os critérios de avaliação. Quem lê o documento, o que acontece se errar e até que erro se admite: verbalize antes de ver a tradução. Documentos de contrato, saúde e segurança: reprovado com um erro grave; e-mails de aviso, até alguns erros leves. Se o critério for definido depois, a linha se move conforme a impressão da tradução. A forma de passar o original está organizada em ["Checklist de conferência antes de usar tradução por IA"](/sns-affiliate-loop/pt-br/2026/12/12/ai-translation-review-checklist/).

## Classifique e conte os erros

Registrar só "está estranho em partes" impede comparar na próxima vez. A tipologia de erros do MQM se compõe de sete grandes dimensões: termos, exatidão, convenções linguísticas (fluência), estilo, convenções de local, adequação ao leitor e design e marcação. Delimite os itens conforme o uso e use sempre os mesmos. A exatidão como "omissão, acréscimo, tradução errada" e termos como "diferente do termo indicado": descreva o sintoma em poucas palavras. Erros sobrepostos no mesmo ponto inflam a contagem; fique com o mais grave. Se o próprio original for duvidoso, separe em coluna própria, fora dos erros da tradução.

| Dimensão | Exemplos a ver | Pontos fáceis de esquecer |
| --- | --- | --- |
| Exatidão | Inversão de negação, falta de condição, troca de sujeito | Ler fluente esconde o desvio de sentido |
| Termos | Traduções de produtos, cargos e termos de negócio desuniformes | Parafrasear por sinônimo parece outra coisa |
| Convenções de local | Formato de datas, moedas, endereços e unidades | Copiar o formato do original tal como está |
| Design e marcação | Títulos, linhas de tabela, links, símbolos de Markdown | Colar só a tradução e quebrar a estrutura |

## Ler tudo ou tirar amostras?

As diretrizes do MQM explicam que a avaliação completa é a mais segura, mas que a avaliação por amostras é comum por custo. Há dois modos: aleatório e estratificado. No estratificado, escolha ciente dos vieses de risco: títulos e abertura, tabelas, legendas e notas de rodapé, trechos deixados em tradução automática. Registre o modo e o alcance da amostragem e repita nas mesmas condições. Ler lugares diferentes a cada vez impede distinguir melhora de sorte.

## Números, nomes próprios e estrutura: conferência mecânica

Antes da leitura humana, faça as conferências fixas. Coloque os números do original e da tradução lado a lado e veja se valores, datas, números de modelo e porcentagens fecham. Confira por busca se URLs, código e nomes de produtos mudaram na tradução. Conte títulos, linhas e colunas de tabelas e itens de listas. A conferência dos números de tabelas feitas por IA serve tal qual em "Procedimento para conferir os números de tabelas feitas por IA". Registrar os erros desta etapa como "checagem mecânica", separada da avaliação humana, permite ver a parte da qualidade da tradução e a do trabalho.

## Registre de forma comparável

Em cada avaliação, guarde nome e versão do modelo, data, prompt, glossário e regras de estilo, original, tradução, avaliador, classificação e gravidade de cada erro e o resultado. Se mudar glossário ou regras de estilo, retraduza com o mesmo conjunto de teste e compare antes e depois. A API do DeepL permite fixar termos por glossário, definir por regras de estilo o formato de datas, números e pontuação e reusar traduções aprovadas com memória de tradução. Ao mudar configurações, veja o que melhorou e o que piorou antes de adotar. Retraduzir ou corrigir à mão também se divide pelo tipo de erro: termos para o glossário, estilo à mão, trechos com sentido quebrado retraduzidos em outras condições.

## Armadilhas comuns

- Deixar-se levar pela fluência e perder erros de sentido
- Pedir que a IA avalie a própria tradução e aprovar o resultado como veio
- Basear-se apenas na semelhança da frase na retrotradução
- Mudar o conjunto de teste a cada vez e perder a comparação de melhora

No fim, finalize como em ["Procedimento de conferência da tradução por IA"](/sns-affiliate-loop/pt-br/2026/12/15/ai-translation-review-check/): original e tradução lado a lado.

## Resumo

- O critério de aprovação é decidido antes de ver a tradução
- Conte os erros com a mesma classificação e gravidade
- Registre o modo de amostragem e repita as mesmas condições
- Números e estrutura em conferência mecânica, guardados à parte da avaliação humana
- Ao mudar configurações, compare antes e depois no mesmo conjunto de teste

## Referências

- MQM Council, «The MQM Error Typology»: [Página](https://themqm.org/mqm-pillars/typology/) (verificado em: 2026-12-15)
- MQM Council, «Sampling»: [Página](https://themqm.org/guidance/sampling/) (verificado em: 2026-12-15)
- Federação Japonesa de Tradutores, «Diretrizes de avaliação da qualidade de tradução»: [Página](https://www.jtf.jp/tips/translation_quality_guidelines) (verificado em: 2026-12-15)
- DeepL, «Customize»: [Página](https://developers.deepl.com/docs/customize/overview.md) (verificado em: 2026-12-15)
