---
layout: post
title: "Quando a resolução de nomes não funciona — verifique a partir do DNS"
description: "Quando a resolução de nomes não funciona, organize os passos para separar a causa na ordem: se conecta por endereço IP, cache de DNS, configuração do servidor DNS, e lado do roteador."
category: network
translation_key: dns-not-resolving
lang: pt-BR
permalink: /pt-br/2026/12/15/dns-not-resolving/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52012.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=dns%20not%20resolving&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Aparece a mensagem "servidor não encontrado", mas o Wi-Fi em si está conectado. Nesse caso, o suspeito é o DNS, responsável pela resolução de nomes. Ao separar a causa pela questão de se a conexão funciona por endereço IP, o local do problema fica visível.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Quando a resolução de nomes não funciona, verifique na ordem: conexão por IP, cache, configuração de DNS, e roteador">
<defs><marker id="arr52012" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Conexão por IP</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Cache</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Config. de DNS</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Roteador</text>
</svg>
<figcaption>Quando não abre pelo nome, o fato de abrir com os números mostra se é um problema do DNS.</figcaption>
</figure>

## Confirme se conecta por endereço IP

Primeiro, veja se alcança o destino não pelo nome, mas pelos números do endereço IP. No Windows, use o `ping` no prompt de comando e confirme se há resposta do gateway padrão e dos servidores DNS. Verificar o endereço IP atual e os servidores DNS com o `ipconfig` é o ponto de partida. Se conecta pelos números mas não abre pelo nome, o problema não é a linha nem o Wi-Fi, e sim do lado da resolução de nomes.

## Limpe o cache de DNS

Se um resultado antigo de resolução ficou no cache, a resolução de nomes pode falhar logo depois de o endereço do destino mudar, por exemplo. No Windows, é possível apagar o cache do cliente DNS com `ipconfig /flushdns`. A explicação do `ipconfig` no Microsoft Learn também registra essa opção. Depois de apagar, abra de novo no navegador.

## Tente resolver pelo nome

Usando o `nslookup`, é possível confirmar o que o servidor DNS retorna para o nome especificado. Na explicação do `nslookup` no Microsoft Learn, é explicado como consultar o servidor DNS. Se o resultado for "não resolve o nome" ou "expira o tempo", suspeite da configuração do lado do servidor DNS ou de problemas de resposta. No troubleshooting do Google Public DNS também há orientação dos passos para confirmar se as consultas ao DNS estão chegando.

## Veja a configuração dos servidores DNS e o lado do roteador

Se a obtenção do endereço IP for automática, normalmente os servidores DNS também são entregues pelo roteador. Se houver configuração manual de DNS no PC, volte temporariamente para a configuração automática e teste. Se a resolução de nomes não funciona em nenhum aparelho, pode resolver com a configuração de DNS do lado do roteador ou com a reinicialização do roteador. Se ficou ruim logo depois de mudar a configuração, priorize desfazer essa mudança.

## Separando pelos sintomas

| Sintoma | Suspeitar de | O que confirmar |
| --- | --- | --- |
| Só não abre pelo nome | Cache e configuração de DNS | `ipconfig /flushdns`, voltar ao automático |
| Não alcança nem por IP | Linha e Wi-Fi | Resposta do gateway com o `ping` |
| Só um site não abre | Resolução de nomes do destino | Confirmar com o `nslookup` |
| Não abre em nenhum aparelho | Lado do roteador | Configuração de DNS e reinicialização |

## Resumo

- Quando não abre pelo nome, primeiro confirme se alcança por endereço IP
- Veja a configuração atual com o `ipconfig` e limpe o cache com o `/flushdns`
- Confirme a resposta do servidor DNS com o `nslookup`
- Se acontece em todos os aparelhos, confirme a configuração e a reinicialização do roteador

Para confirmar a linha em si, consulte também o [artigo sobre como escolher a internet residencial](/sns-affiliate-loop/pt-br/2026/12/09/iteration-068-home-internet-line/); e para o ambiente de rede de toda a casa, o [artigo sobre a rede do home office no trabalho remoto](/sns-affiliate-loop/pt-br/2026/12/09/iteration-139-home-office-network/).

Leia também: Quando não consegue conectar à VPN — separe a causa na ordem: linha, dados de login, configuração do aplicativo e contato interno, Quando o LED do cabo LAN não acende — veja na ordem: encaixe, porta, cabo e configuração, Separando a lentidão da área de trabalho remota — veja na ordem: linha, PC do destino, carga de exibição e horário, Quando não conecta por IPv6 — separe linha, roteador e terminal, Quando o SSID de 5GHz não aparece — confirme o terminal e o roteador

## Referências

- Microsoft Learn, «ipconfig»: [Página](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig) (verificado em: 2026-12-15)
- Microsoft Learn, «nslookup»: [Página](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup) (verificado em: 2026-12-15)
- Google for Developers, «Troubleshooting | Public DNS»: [Página](https://developers.google.com/speed/public-dns/docs/troubleshooting) (verificado em: 2026-12-15)
