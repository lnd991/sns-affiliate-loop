---
layout: post
title: "Revisando as configurações de DNS — itens para inspecionar a resolução de nomes de casa e como voltar"
description: "Ao revisar as configurações de DNS, organize o registro dos valores atuais, a confirmação de onde estão definidos (PC, roteador, terminal), os itens prioritários, e o teste depois da mudança e a forma de voltar."
category: network
translation_key: dns-settings-review
lang: pt-BR
permalink: /pt-br/2026/12/15/dns-settings-review/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52085.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Troca de linha, troca de roteador, adição de terminal de trabalho. Em volta desses momentos, pode acontecer de só as configurações de DNS ficarem antigas. O objetivo da revisão não é introduzir uma "configuração mais rápida", e sim entender onde e o que está definido agora, e reduzir sobreposições que você não sabe explicar. O pré-requisito é deixar um estado em que seja possível voltar antes de mudar.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="A revisão das configurações de DNS avança na ordem: registro, confirmação do estado atual, itens prioritários, mudança uma a uma, e confirmação e registro">
<defs><marker id="arr-dns-settings-review" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="76" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Registro</text>
<path d="M144 75H168" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="168" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="236" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Estado atual</text>
<path d="M304 75H328" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="328" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="396" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Prioridades</text>
<path d="M464 75H488" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="488" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="556" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Mudar um a um</text>
<path d="M624 75H648" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="648" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="716" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. Confirmar e registrar</text>
</svg>
<figcaption>Registre antes de mudar, avance um a um a partir dos itens de maior prioridade e, ao terminar, atualize o registro.</figcaption>
</figure>

## Anote as configurações atuais antes de revisar

No Windows, executando `ipconfig /all` no prompt de comando, é possível listar as configurações até os endereços dos servidores DNS de cada adaptador. A explicação no Microsoft Learn também registra que o ipconfig é um comando usado para exibir os valores de configuração TCP/IP e atualizar as configurações de DNS. Abra também a tela de administração do roteador e as configurações de Wi-Fi do smartphone e anote os valores atuais da mesma forma. No procedimento do Google Public DNS, também é recomendado anotar o endereço dos servidores atuais antes de mudar. Se você deixar no bloco de notas três pontos — data, motivo e valor original —, a decisão de voltar quando ficar ruim fica mais rápida.

## As configurações se dividem em "PC, roteador e terminal"

A definição de DNS não está em um único lugar. Há várias camadas: o valor que o roteador distribui para todos os terminais por DHCP, o valor colocado manualmente no PC, o "DNS privado" do smartphone ou o DoH do navegador (DNS via HTTPS), entre outros. Na orientação do 1.1.1.1 da Cloudflare, também é explicado que por padrão são usados os servidores DNS do provedor e que o destino da mudança pode ser escolhido por terminal e por roteador. Se sobrar configuração manual no PC, ela pode ter prioridade sobre o valor do lado do roteador. Primeiro organize, camada por camada, "automático ou manual", e confira também se não colocou o mesmo endereço de DNS tanto no primário quanto no secundário. O Google também orienta definir pelo menos dois endereços pela confiabilidade e não especificar o mesmo valor.

## Itens a ver com prioridade

Não mude tudo de uma vez; confirme na ordem a seguir.

- Se sobrou configuração manual sem motivo (no básico, volte à obtenção automática e observe)
- Se o endereço do provedor anterior ou de um roteador antigo ficou em IPv4 ou IPv6
- Se o secundário não está sem configuração, ou com o mesmo valor do primário
- Se a VPN, o navegador ou as configurações do terminal não estão sobrepondo o DNS
- Se o mesmo sintoma aparece também nos terminais da família

Os itens de inspeção do lado do roteador estão no [artigo de revisão das configurações do roteador](/sns-affiliate-loop/pt-br/2026/12/15/router-settings-review/), e as configurações do lado do Wi-Fi no artigo de revisão das configurações do Wi-Fi.

## Decida o que ver pelos sintomas

O DNS se divide em papéis entre o resolvedor, que faz as consultas em seu lugar, e o servidor autoritativo, que detém as informações do domínio (RFC 1034). Se só um site está estranho e se nenhum nome resolve, o lugar a suspeitar é diferente.

| Sintoma | O que ver primeiro | O que confirmar |
| --- | --- | --- |
| Nenhum terminal resolve nomes | Roteador | DNS do upstream, reinicialização |
| Só um PC específico | Configuração do PC | DNS manual, VPN, hosts |
| Só um site não abre | Terminal e navegador | Cache, DoH, DNS privado |
| Ficou ruim logo após mudar | Mudança anterior | Voltar ao valor original |
| Só fora de casa não abre | Terminal | Configuração individual por rede |

## Mude um a um, até a confirmação e o registro

Depois de mudar, apague o cache de DNS com `ipconfig /flushdns` e abra de novo no navegador. O Microsoft Learn também explica o uso de apagar o cache em problemas de DNS. No procedimento do Google, há orientação de testar abrindo pelo nome e pelo endereço IP. Se abre por IP mas não pelo nome, suspeite da configuração de DNS. Ao contrário, se não abre de nenhum dos dois jeitos, confirme primeiro a linha ou o lado do Wi-Fi. A separação da resolução de nomes está reunida no [artigo sobre quando a resolução de nomes não funciona](/sns-affiliate-loop/pt-br/2026/12/15/dns-not-resolving/). Use por um tempo e, se houver problema, volte; por último, registre de novo a data da mudança, o valor e o motivo.

## Resumo

- A revisão começa não pela mudança, e sim por registrar os valores atuais do PC, do roteador e do terminal
- A configuração manual volta à obtenção automática se não houver motivo, e veja tanto IPv4 quanto IPv6
- Primário e secundário ficam com endereços diferentes, e confirme a origem da sobreposição camada por camada
- Mude um a um, juntando a limpeza do cache e a confirmação por nome e por IP
- Se houver problema, volte ao valor original e atualize a data, o valor e o motivo da mudança

## Referências

- Google for Developers, «Get Started | Public DNS»: [Página](https://developers.google.com/speed/public-dns/docs/using) (verificado em: 2026-12-15)
- Cloudflare Docs, «Set up | 1.1.1.1»: [Página](https://developers.cloudflare.com/1.1.1.1/setup/) (verificado em: 2026-12-15)
- Microsoft Learn, «ipconfig»: [Página](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig) (verificado em: 2026-12-15)
- RFC 1034, «Domain Names - Concepts and Facilities»: [Página](https://www.rfc-editor.org/rfc/rfc1034.html) (verificado em: 2026-12-15)
