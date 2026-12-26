---
layout: post
title: "Procedimento de diagnostico quando o Wi-Fi reconecta com frequencia"
description: "Quando o Wi-Fi cai e reconecta com frequencia, organize o procedimento para conferir em ordem a configuracao de economia de energia do aparelho, o sinal de radio e o canal, a obtencao do endereco IP e as configuracoes e o firmware do roteador."
category: network
translation_key: router-reconnects
lang: pt-BR
permalink: /pt-br/2026/12/15/router-reconnects/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52101.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Quando o Wi-Fi cai a cada poucos minutos e reconecta, a videoconferencia e o trabalho online param no meio. Se a luz do roteador apaga e acende de novo, e "reinicio"; se a luz fica acesa e so o aparelho cai, e "reconexao", e o lugar a suspeitar e diferente. A seguir, organize o diagnostico na ordem de menor esforco.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Quando a reconexao do Wi-Fi e frequente, confira em ordem a configuracao do aparelho, o sinal e a interferencia, o endereco IP e o proprio roteador">
<defs><marker id="arrRouterReconnects" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Config. do aparelho</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterReconnects)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Radio e interferencia</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterReconnects)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Endereco IP</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterReconnects)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Roteador</text>
</svg>
<figcaption>Quando a reconexao e frequente, confira a partir do aparelho; se acontece com todos os aparelhos da casa, olhe o roteador.</figcaption>
</figure>

## Separar "reconexao" de "reinicio"

Primeiro, confira qual dos dois fenomenos esta acontecendo. No reinicio, a luz apaga uma vez e leva de dezenas de segundos a alguns minutos ate acender de novo. Na reconexao, a luz continua acesa, so o icone de Wi-Fi cai e reconecta em segundos. O suporte da Microsoft explica que, enquanto a barra de sinal sobe e desce, a conexao esta em processamento. Se for reconexao, confira o aparelho e o endereco IP antes de suspeitar de alimentacao ou calor. A verificacao do lado do reinicio esta reunida no artigo sobre reinicios frequentes do roteador.

## Conferir a configuracao de economia de energia do aparelho

Em notebooks Windows, o adaptador Wi-Fi pode desligar por economia de energia apos certo tempo, reconectando a cada uso. O suporte da Microsoft aponta dois pontos: nas propriedades do adaptador Wi-Fi no Gerenciador de Dispositivos, desmarcar "Permitir que o computador desligue este dispositivo para economizar energia"; e nas opcoes de energia, definir "Configuracoes do adaptador sem fio" para desempenho maximo. Atualizar tambem o driver facilita comparar a mudanca no comportamento das quedas.

## Rever o sinal de radio e o canal

Depois, o sinal de radio. A Apple recomenda unificar o SSID de cada banda em um unico nome, deixar o canal em automatico e usar largura de 20MHz na faixa de 2.4GHz. A faixa de 2.4GHz sofre interferencia facil de micro-ondas e aparelhos Bluetooth, e pode coincidir com o canal do roteador do vizinho. A Microsoft tambem orienta como mudar de canal para reduzir interferencias. Distancia, paredes e moveis metalicos tambem influenciam, portanto veja tambem o artigo de contramedidas para lugares sem sinal de Wi-Fi.

## Conferir se o endereco IP esta sendo obtido

Se a cada queda aparece "sem internet", suspeite da obtencao do endereco IP. No Windows, execute `ipconfig` no prompt de comando e veja se o endereco IPv4 virou 169.254.x.x. Segundo o suporte da Microsoft, esse e o estado em que o endereco IP nao foi obtido do roteador, e e preciso conferir se o DHCP esta ativo. Pegue um endereco de novo com `ipconfig /release` e `ipconfig /renew`; se nao resolver, veja a configuracao de DHCP do roteador. Se ha varios servidores DHCP, os enderecos se sobrepoe e fica instavel, por isso a Apple recomenda manter apenas um. O tempo de emprestimo (lease) tambem se relaciona com o intervalo das quedas. O RFC 2131 define o fluxo em que o aparelho pede extensao, o servidor retorna recusa se o endereco nao for valido, e o aparelho pega a configuracao de novo.

## Conferir as configuracoes e o firmware do roteador

Por ultimo, o lado do roteador. Os cinco pontos que o guia do Ministerio de Assuntos Internos e Comunicacoes do Japao para Wi-Fi domestico aponta sao: criptografia com WPA2/WPA3, senha dificil de adivinhar, equipamento dentro do periodo de suporte, firmware atualizado e verificacao periodica das configuracoes. A Apple tambem recomenda atualizacao automatica de firmware e WPA3 (ou modo de transicao WPA2/WPA3 se houver equipamentos sem suporte). Apos mudar a configuracao, remova a rede em cada aparelho e reconecte para aplicar.

## Diagnosticar pelos sintomas

| Sintoma | Lugar a suspeitar | O que conferir |
| --- | --- | --- |
| Cai em intervalos fixos de tempo | Economia de energia do aparelho | Gerenciamento de energia do adaptador, plano de energia |
| Cai em um quarto ou horario especifico | Radio e interferencia | Canal, largura de 2.4GHz, distancia |
| Apos a queda, "sem internet" | Endereco IP | 169.254.x.x, release e renew |
| Todos os aparelhos da casa caem juntos | Proprio roteador | Firmware, luzes, numero de aparelhos conectados |

## Resumo

- Se a luz acende de novo e reinicio; se fica acesa, e reconexao — classifique o fenomeno
- Confira primeiro a economia de energia do adaptador Wi-Fi do aparelho e o driver
- Rever o canal, a largura de 2.4GHz e a unificacao do SSID
- Conferir se o endereco IP esta sendo obtido e investigar duplicidade de DHCP e o lease
- Se continuar, atualize firmware e criptografia para as versoes mais recentes

Para as configuracoes do Wi-Fi domestico como um todo, veja tambem o artigo sobre as [configuracoes de seguranca do Wi-Fi domestico](/sns-affiliate-loop/pt-br/2026/12/09/iteration-073-home-wifi-security/).

Leia tambem: Quando o Wi-Fi parece lento so a noite — ordem para conferir nas mesmas condicoes

## Referências

- Suporte da Microsoft, «Fix Wi-Fi connection issues in Windows»: [Pagina](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) (verificado em: 2026-12-15)
- Apple Support, «Recommended settings for Wi-Fi routers and access points»: [Pagina](https://support.apple.com/en-us/102766) (verificado em: 2026-12-15)
- Ministerio de Assuntos Internos e Comunicacoes do Japao, «Uso seguro de redes sem fio (Wi-Fi) (garantia de seguranca)»: [Pagina](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (verificado em: 2026-12-15)
- IETF RFC 2131, «Dynamic Host Configuration Protocol»: [Pagina](https://www.rfc-editor.org/rfc/rfc2131) (verificado em: 2026-12-15)
