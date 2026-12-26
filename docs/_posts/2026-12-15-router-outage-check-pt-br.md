---
layout: post
title: "Como verificar se e problema do roteador — isole em ordem a linha, o roteador e os aparelhos"
description: "Quando a internet nao conecta, organize o procedimento de verificacao para isolar em ordem a falha da operadora da linha, o mau funcionamento do roteador e o problema do aparelho."
category: network
translation_key: router-outage-check
lang: pt-BR
permalink: /pt-br/2026/12/15/router-outage-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52076.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Quando a internet para de conectar de repente, a primeira suspeita e o roteador. Mas se o problema e uma falha da operadora da linha, reiniciar ou trocar o roteador nao muda nada. Ao contrario, se a causa e o roteador, esperar informacoes de falha nao restaura a conexao. Primeiro, separe "e do lado da linha ou do lado do aparelho".

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Para verificar se e falha do roteador, avance na ordem: registrar os sintomas, luzes e painel, informacoes de falha da linha, comparacao com conexao direta, reinicio e consulta">
<defs><marker id="arr-router-outage-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. Registrar sintoma</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. Luzes e painel</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. Falha da linha</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. Comparar direto</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. Reiniciar e pedir ajuda</text>
</svg>
<figcaption>Ao eliminar primeiro a possibilidade do lado da linha antes de suspeitar do roteador e dos aparelhos, voce evita rodeios.</figcaption>
</figure>

## Primeiro, registrar os sintomas em uma frase

Antes de isolar o problema, anote "desde quando, em qual aparelho, o que nao funciona". O lugar a suspeitar muda conforme o caso: se paginas web nao abrem, se apenas um aplicativo especifico falha, ou se o Wi-Fi esta conectado. Se acontece com outro aparelho tambem, o impacto e amplo; se e so um, a chance de ser do aparelho e alta. Registre tambem o horario.

## Ver o estado pelas luzes e pelo painel de administracao

As luzes do aparelho geralmente se dividem em alimentacao, lado da linha, LAN, Wi-Fi etc. Como o significado das cores e do aceso ou piscar difere por modelo, nao conclua defeito apenas pela aparencia e compare com o manual. No painel de administracao, confira o estado da conexao com a linha, a obtencao do endereco IP e a versao do firmware. Como ler isso e detalhado no artigo que verifica o significado das luzes do roteador.

## Ver as informacoes de falha da operadora da linha e do provedor

A NTT East publica no site oficial avisos sobre falhas, interrupcoes e desastres nos servicos de comunicacao. Confira as informacoes de falha da operadora da linha contratada e do provedor no mesmo periodo. Se e uma falha regional geral ou manutencao, mexer no roteador nao resolve. Verifique tambem a influencia de queda de energia e obras.

| Sintoma | Lugar a suspeitar primeiro | Como confirmar |
| --- | --- | --- |
| Nenhum aparelho conecta | Linha / roteador | Informacoes de falha, luzes, reinicio |
| So um aparelho nao conecta | Aparelho | Testar em outro aparelho, configuracao Wi-Fi do aparelho |
| Wi-Fi aparece mas nao comunica | Roteador ate a linha | Estado da conexao no painel de administracao |
| So a velocidade e baixa | Linha, sinal de radio, aparelho | Comparar com conexao direta, igualar condicoes de medicao |

## Comparar com conexao direta e reduzir o lugar do problema

Se possivel, conecte o PC diretamente na unidade terminal da linha (ONU ou modem), sem o roteador, e compare o mesmo site com a rota via roteador. A TP-Link tambem orienta comparar downloads nas mesmas condicoes com e sem o roteador. Se melhorar na conexao direta, o problema e do roteador; se nao, resta a linha ou o PC. Em rede sem fio, veja tambem a diferenca com o cabo. Para velocidade, e util o artigo sobre o que conferir quando a velocidade do roteador esta baixa.

## Verificar reinicio e fiacao uma a uma

O basico do reinicio e desligar a unidade terminal da linha e o roteador, esperar um pouco e ligar novamente na ordem: unidade terminal, depois roteador. Nos cabos, cuidado para nao trocar a entrada do lado da linha com a do lado LAN. A TP-Link tambem informa que a velocidade pode mudar apos o reinicio. Nao repita muitas vezes; verifique o resultado uma vez a cada reinicio. Se apos o reinicio nao obter endereco IP, pode ser ausencia de resposta do DHCP. O DHCP e o mecanismo que empresta enderecos por um periodo determinado, e sem resposta o aparelho pode continuar usando um endereco antigo ate expirar (RFC 2131).

## Para quem pedir ajuda quando nao resolve

Sem falha do lado da linha, sem melhora na conexao direta e com o mesmo sintoma em varios aparelhos, consulte o provedor ou a operadora da linha. Se funciona na conexao direta mas so vai mal via roteador, o suporte do fabricante e o indicado. Antes de contatar, reuna modelo, versao do firmware, horario de ocorrencia, estado das luzes e passos ja testados, e a explicacao sera mais curta. Se desconexoes e reinicios se repetem com frequencia, confira tambem o artigo sobre [reconexoes e reinicios frequentes do roteador](/sns-affiliate-loop/pt-br/2026/12/15/router-reconnects/).

## Resumo

- Primeiro separe se o problema e "linha, roteador ou aparelho", e registre o sintoma e o horario
- Como o significado das luzes difere por modelo, confirme no manual e no painel de administracao
- Veja as informacoes de falha da operadora e reduza a causa comparando com a conexao direta
- No reinicio, confira o resultado uma vez a cada vez; se nao resolver, procure ajuda com o modelo e o historico

Leia tambem: Como verificar se e falha da LAN cabeada — isole em ordem cabo, porta e linha, Como verificar se e falha da fibra optica — isole pelas luzes do ONU e informacoes de obra e defeito, Como verificar se e falha da VPN — ordem do diagnostico e itens a registrar, [Como verificar se e falha do repetidor — isole em ordem roteador principal, repetidor e linha](/sns-affiliate-loop/pt-br/2026/12/15/repeater-outage-check/), Como verificar se e falha do ONU — inspecione em ordem alimentacao, luzes e cabos, Como verificar se e falha do equipamento mesh Wi-Fi — procedimento para separar subunidade offline e parada da linha

## Referências

- NTT East, «Sobre defeitos, falhas e desastres»: [Pagina](https://www.ntt-east.co.jp/info/trouble.html) (verificado em: 2026-12-15)
- TP-Link, «Sobre a velocidade do roteador»: [Pagina](https://www.tp-link.com/jp/support/faq/690/) (verificado em: 2026-12-15)
- RFC 2131, «Dynamic Host Configuration Protocol»: [Pagina](https://www.rfc-editor.org/rfc/rfc2131) (verificado em: 2026-12-15)
