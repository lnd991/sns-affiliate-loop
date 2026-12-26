---
layout: post
title: "Entender os limites gratuitos da tradução por IA — compare caracteres, funções e tratamento de dados"
description: "Com base em informações oficiais do DeepL gratuito, Google Cloud Translation e Azure Translator, organiza o número de caracteres do limite gratuito, as funções disponíveis, as diferenças de contagem, como estimar se basta para seu uso e a conferência dos dados antes de colar."
category: ai
translation_key: ai-translation-free-tier
lang: pt-BR
permalink: /pt-br/2026/12/15/ai-translation-free-tier/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52194.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20free%20tier&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

A expressão "gratuito" da tradução por IA muda completamente de conteúdo por serviço. Ferramentas de tela se limitam por caracteres mensais e funções; APIs, por franquia mensal ou limites por hora. Comparando só números, perde-se de vista diferenças de função e limite. Aqui organizamos, a partir do que se pôde conferir nas páginas oficiais, como ler o limite gratuito e conferir se basta.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Confira o limite gratuito na ordem: caracteres, funções disponíveis, tratamento de dados e se basta para o uso">
<defs><marker id="arrow-ai-translation-free-tier" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Caracteres</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-free-tier)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Funções disponíveis</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-free-tier)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. Tratamento de dados</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-free-tier)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. Julgar pelo uso</text>
</svg>
<figcaption>Não decida pelo tamanho do número de caracteres: confira na ordem funções e tratamento de dados.</figcaption>
</figure>

## O limite gratuito é definido por "caracteres, funções e tratamento de dados"

Veja o limite gratuito em três partes: caracteres, funções e tratamento de dados. Se a contagem é por mês ou por hora muda o comportamento em uso longo. Mesmo traduzindo texto, tradução de arquivos, glossário e manutenção de layout podem ser em outra franquia. Como no gratuito o tratamento da entrada pode diferir do pago, confira o tratamento dos dados antes mesmo dos caracteres.

## Limite gratuito de ferramenta: versão gratuita do DeepL

Na página de preços do DeepL, a versão gratuita traduz 50.000 caracteres de texto por mês, tradução de arquivos 1 vez por mês até 5 MB por arquivo, um glossário (5 itens por par de idiomas) e 1 tradução guardada. Bastante para traduzir textos na tela, mas inadequado para traduzir PDFs e Word todos os dias. O número de traduções de arquivos é a linha de corte do limite gratuito.

## Limite gratuito de API: Google Cloud Translation e Azure Translator

As APIs também têm franquia gratuita. Na página de preços do Google Cloud Translation, nos planos Basic e Advanced os primeiros 500.000 caracteres por mês são gratuitos, aplicados como créditos de 10 dólares mensais. Os créditos somam Basic e Advanced, sem acúmulo, e não se aplicam à tradução de documentos formatados. Na página de preços do Azure Translator, a camada gratuita F0 oferece até 2 milhões de caracteres por mês (combinação de tradução padrão e treinamento de tradução customizada). Porém, na página de limites do Microsoft Learn, consta que a F0 tem 2 milhões de caracteres por hora e 50.000 caracteres por pedido somando todos os idiomas-alvo. Como a API cobra ao passar do limite gratuito, confira antes o cadastro do cartão e o limite de gastos.

## A mesma contagem de caracteres difere por serviço

A contagem de caracteres também difere por serviço. O Google conta por caractere (code point) incluindo espaços, e caracteres não traduzidos incluídos no pedido entram na conta. O Azure conta por idioma-alvo: 3.000 caracteres em 3 idiomas contam 9.000. O DeepL limita pelo total mensal. Mesmo o mesmo material muda o consumo pelo número de idiomas e pela presença de espaços, portanto não se compara simplesmente.

## Estime se basta para o seu uso

Primeiro conte os caracteres dos materiais que costuma traduzir com o contador do editor de textos e multiplique pela frequência mensal. Material de 10.000 caracteres 5 vezes por mês soma 50.000, o tamanho da franquia mensal do DeepL gratuito. A tradução de arquivos também consome franquia de usos, à parte dos caracteres. Ao chegar perto do limite, aja nessa ordem: dividir pedidos, reduzir os idiomas, usar outro serviço junto. O que delegar a qual ferramenta está em ["Como dividir o uso da tradução por IA"](/sns-affiliate-loop/pt-br/2026/12/15/ai-translation-when-to-use/), e a diferença para os limites gratuitos dos chats de IA em ["Entender os limites gratuitos do chat de IA"](/sns-affiliate-loop/pt-br/2026/12/15/ai-chat-free-tier/).

## Tratamento de dados a conferir antes de usar o limite gratuito

O tratamento do original colado não é igual nas versões gratuita e paga. Na tabela comparativa do DeepL, o item "não usa para treinamento" não consta no gratuito, mas sim nos planos pagos. Nomes de clientes, materiais pré-contrato e dados de pessoal: confira regras internas e a política de privacidade antes de colar e, se necessário, substitua nomes próprios. O procedimento de conferência da tradução está em ["Procedimento de conferência da tradução por IA"](/sns-affiliate-loop/pt-br/2026/12/15/ai-translation-review-check/).

## Resumo

- Veja o limite gratuito em conjunto: caracteres, funções e tratamento de dados
- DeepL gratuito: 50.000 caracteres por mês e 1 arquivo por mês; Google 500.000 por mês; Azure F0 2 milhões por mês
- A contagem difere por serviço e muda com o número de idiomas e espaços
- Estime pelos caracteres dos seus materiais e frequência; perto do limite, divida e use alternativas
- Documentos confidenciais: antes de colar no gratuito, confira configuração de treinamento e termos

## Referências

- DeepL, «Pricing»: [Página](https://www.deepl.com/en/pro) (verificado em: 2026-12-15)
- Google Cloud, «Cloud Translation pricing»: [Página](https://cloud.google.com/translate/pricing) (verificado em: 2026-12-15)
- Microsoft Learn, «Service limits - Translator»: [Página](https://learn.microsoft.com/en-us/azure/ai-services/translator/service-limits) (verificado em: 2026-12-15)
- Microsoft Azure, «Azure Translator in Foundry Tools pricing»: [Página](https://azure.microsoft.com/en-us/pricing/details/cognitive-services/translator/) (verificado em: 2026-12-15)
