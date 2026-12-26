---
layout: post
title: "Verificar se o problema e o repetidor Wi-Fi — isolar na ordem: aparelho principal, repetidor e linha"
description: "Quando o repetidor Wi-Fi apresenta falhas, este artigo organiza o passo a passo para isolar, em ordem: confirmacao do destino de conexao, local de instalacao, configuracoes do repetidor e falhas no aparelho principal ou na linha."
category: network
translation_key: repeater-outage-check
lang: pt-BR
permalink: /pt-br/2026/12/15/repeater-outage-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52223.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=repeater%20outage%20check&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Quando o repetidor colocado para estender o Wi-Fi pela casa comeca a falhar, fica tentando suspeitar do aparelho principal e da linha. Mas o repetidor e apenas um salto entre o aparelho principal e o terminal. O caminho mais curto e isolar na ordem: esta conectado ao repetidor, esta recebendo o sinal do aparelho principal, ou o problema esta na linha.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Para verificar falhas do repetidor, siga a ordem: confirmar destino de conexao, registrar sintomas, local de instalacao, configuracoes e aparelho principal, linha e consulta">
<defs><marker id="arr-repeater-outage-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. Confirmar conexao</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. Registrar sintomas</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. Local</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. Config e principal</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. Linha e consulta</text>
</svg>
<figcaption>Como o repetidor fica no meio, verifique em sequencia tanto o lado do terminal quanto o do aparelho principal.</figcaption>
</figure>

## Primeiro, verifique "esta conectado ao repetidor"

Confirme o SSID que o terminal esta exibindo. Se o aparelho principal e o repetidor usam o mesmo SSID, nao da para distinguir a qual esta conectado. Nos passos de configuracao da TP-Link tambem e recomendado renomear o SSID do lado do repetidor para distinguir com seguranca o aparelho principal do repetidor. Separando os SSIDs, da para distinguir "conecta ao repetidor mas nao trafega" e "o proprio SSID do repetidor nao aparece".

## Registre os sintomas e separe os pontos suspeitos

Anote em uma frase "desde quando, em qual terminal, o que nao funciona". Mesmo um mesmo "nao conecta", o ponto suspeito muda conforme o sintoma.

| Sintoma | Suspeitar primeiro | Como verificar |
| --- | --- | --- |
| O SSID do repetidor nao aparece | Alimentacao ou defeito do repetidor | Energia, luzes, tela de gerenciamento |
| Conecta ao repetidor, mas lento ou cai | Local de instalacao, recepcao do sinal | Distancia do principal, obstaculos, banda |
| So via repetidor nao trafega | Configuracao do repetidor, compatibilidade com o principal | Tela de gerenciamento, DHCP e filtro MAC do principal |
| Nao funciona nem ligado direto ao principal | Aparelho principal ou linha | Testar por cabo, ver avisos de falha |
| So um terminal especifico falha | Lado do terminal | Comparar com outro terminal |

## Verifique o local de instalacao e a recepcao do sinal

O repetidor recebe o sinal do aparelho principal e retransmite. Longe demais do principal, o sinal recebido e fraco e a qualidade nao melhora nem retransmitindo. Coloque-o no meio entre o aparelho principal e o local sem sinal, longe de obstaculos e fontes de interferencia como o micro-ondas. Ao mudar de posicao, repita a mesma verificacao no mesmo lugar e com o mesmo terminal para comparar, sem mudar varias condicoes de uma vez. Se as quedas se repetem, [isolamento quando o Wi-Fi cai] tambem ajuda.

## Veja a tela de gerenciamento e as configuracoes do repetidor

Na tela de gerenciamento do repetidor, confirme o estado de conexao com o aparelho principal, o SSID, o modo de seguranca e a versao do firmware. Na configuracao inicial, o fluxo comum e conectar ao SSID do repetidor, abrir a tela de gerenciamento, buscar o SSID do principal e digitar a senha (passos da TP-Link). A mesma empresa alerta que, se o filtro de endereco MAC estiver ativo, o servidor DHCP desativado ou o SSID oculto ativo no aparelho principal, o repetidor pode nao conseguir conectar. Apos mudar configuracoes, teste uma por vez.

## Elimine as possibilidades do aparelho principal e da linha

Perto do repetidor, conecte-se direto ao SSID do aparelho principal e teste abrir o mesmo site. Se funciona direto ao principal e falha so via repetidor, o problema e do repetidor; se falha dos dois jeitos, e do principal ou da linha. Se o mesmo sintoma ocorre tambem por cabo LAN, a chance de estar fora do repetidor e grande. Verifique as informacoes de falha da operadora de linha (como a NTT East) no mesmo horario. Mesmo com o terminal "conectado", pode nao receber endereco por DHCP e nao trafegar, e ate expirar o lease ele pode seguir usando o endereco antigo (RFC 2131). O panorama completo do isolamento esta em [verificar se e falha do Wi-Fi]; o lado do aparelho principal, em [verificar se e falha do roteador](/sns-affiliate-loop/pt-br/2026/12/15/router-outage-check/).

## Resumo

- Primeiro confirme pelo SSID "esta conectado ao repetidor", e mantenha os SSIDs do principal e do repetidor separados
- Registre os sintomas; ao mudar o local, compare nas mesmas condicoes e teste um por vez
- Elimine as causas externas na ordem: direto ao principal, cabo, avisos de falha
- Se nao resolver, consulte com modelo, versao do firmware, horario de ocorrencia e passos testados

Leia tambem: [Escolher o local do repetidor Wi-Fi — confirmar na ordem distancia, altura e obstaculos em relacao ao aparelho principal](/sns-affiliate-loop/pt-br/2026/12/15/repeater-placement/)

## Referências

- TP-Link "Sobre a configuracao inicial do repetidor (navegador web)": [Pagina](https://www.tp-link.com/jp/support/faq/1577/) (verificado em: 2026-12-15)
- TP-Link "Sobre os passos de configuracao inicial do repetidor Wi-Fi": [Pagina](https://www.tp-link.com/jp/support/faq/1699/) (verificado em: 2026-12-15)
- NTT East "Sobre defeitos, falhas e desastres": [Pagina](https://www.ntt-east.co.jp/info/trouble.html) (verificado em: 2026-12-15)
- RFC 2131 "Dynamic Host Configuration Protocol": [Pagina](https://www.rfc-editor.org/rfc/rfc2131) (verificado em: 2026-12-15)
