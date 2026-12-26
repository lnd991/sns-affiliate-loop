---
layout: post
title: "Como guardar os registros quando aparece a tela azul"
description: "Quando aparece a tela azul (erro de código de parada), organize os passos para guardar a informação da tela, o log de eventos e os arquivos de dump, e usar na separação da causa."
category: device
translation_key: iteration-151-device-bsod-record
lang: pt-BR
permalink: /pt-br/2026/12/15/iteration-151-device-bsod-record/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51007.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=device%20bsod%20record&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

A tela azul é a tela de "bug check (erro de código de parada)" em que o Windows para o processamento quando julga que não pode continuar operando com segurança. Na maioria, a reinicialização volta às operações normais, mas se repetir com o mesmo código de parada, ajudam os registros para estreitar a causa. Aqui organizamos a informação que vale guardar logo após a tela aparecer e o lugar e o uso dessa guarda.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Ao aparecer a tela azul, fotografe a tela, anote o código de parada, guarde dump e logs e avance para busca e consulta">
<defs><marker id="arr151" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Fotografar a tela</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Código de parada</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Dump e logs</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Busca e consulta</text>
</svg>
<figcaption>Antes de reiniciar, fotografe a tela, anote o código de parada, guarde dump e logs e avance para busca e consulta.</figcaption>
</figure>

## Primeiro anote a informação da tela

Na tela do código de parada, na parte de baixo podem aparecer o código de parada, como `PAGE_FAULT_IN_NONPAGED_AREA` ou `MEMORY_MANAGEMENT`, e o nome do módulo em execução. Para a tela, basta fotografar com o celular. Junto, se anotar a data e hora da ocorrência e a operação imediatamente anterior, serve para a separação posterior.

- Código de parada (nome do código em letras e o número no formato `0x...`)
- O nome do módulo, se estiver exibido (`〜.sys` etc.)
- Data e hora da ocorrência e a operação feita logo antes (atualização, retirada e inserção de aparelho, instalação de software)
- Se o mesmo sintoma continua após a reinicialização ou voltou de uma vez

Além disso, a Microsoft explica que no Windows 11, da versão 24H2 em diante, a tela na parada fica preta e que cor e exibição diferem por versão. Mesmo com aparência diferente, o tratamento como código de parada é o mesmo.

## Pare a reinicialização automática e deixe o dump

Se o PC reinicia logo depois da parada, não há intervalo para confirmar a tela. Primeiro abra "configurações avançadas do sistema" e avance em **propriedades do sistema → avançado → inicialização e recuperação → configurações**, e ponha **escrever informações de depuração** em **despejo automático de memória**. No procedimento da Microsoft, reinicie depois da configuração para aplicar.

O destino de guardar o arquivo de dump é fixado por tipo.

| Tipo de dump | Destino |
| --- | --- |
| Despejo pequeno de memória (256KB) | `%SystemRoot%\Minidump` |
| Despejo de memória do kernel | `%SystemRoot%\MEMORY.DMP` |
| Despejo completo de memória | `%SystemRoot%\MEMORY.DMP` |
| Despejo automático de memória | `%SystemRoot%\MEMORY.DMP` |

O dump é material para investigar a causa, mas usa espaço. Se o disco estiver com pouco espaço livre, é tranquilo fazer antes uma arrumação como a do artigo do espaço livre do PC.

## Confirme a data e hora no log de eventos

Após a reinicialização, abra no visualizador de eventos "logs do Windows → sistema" e confirme os erros graves que aparecem antes e depois da data e hora da parada. A Microsoft também cita, como primeiro passo do troubleshooting, a confirmação do código de parada no log de eventos. Mesmo perdendo a foto da tela, pode conseguir daí a pista do código de parada.

## A ordem de separar quando reincide

Reunidos os registros, separe seguindo os passos básicos que a Microsoft cita.

1. Se houver hardware adicionado logo antes, retire-o e reinicie
2. Se não liga, inicialize em modo de segurança
3. No gerenciador de dispositivos, confirme os aparelhos com "!" e atualize o driver
4. Garanta o espaço livre do disco (a Microsoft cita como referência 10 a 15%)
5. Aplique o Windows Update
6. Se não melhorar, use opções de recuperação como a restauração do sistema

Na análise da Microsoft, a causa dos erros de parada são drivers de terceiros cerca de 70%, hardware cerca de 10%, código da Microsoft cerca de 5%, e os cerca de 15% restantes são danos de memória que não se analisam. Ou seja, nem sempre se identifica a causa a partir dos registros. Para a confirmação das atualizações, também ajuda o [artigo de manutenção do PC no trabalho remoto](/sns-affiliate-loop/pt-br/2026/12/09/iteration-079-home-office-pc-maintenance/).

## Modelo da nota de registro

Se reunir os itens seguintes na nota, a busca e a consulta ao suporte fluem.

- Data e hora da ocorrência e o software em uso naquele momento
- Código de parada e nome do módulo (se houver foto da tela, junte)
- Operação imediata anterior (atualização, conexão de periféricos, mudança de configurações)
- Nome e destino dos arquivos de dump
- O tratamento testado e os sintomas depois disso

Se a forma de desligar ou de reiniciar é estranha, faça em paralelo a confirmação da energia e da fiação. Os itens de confirmação estão reunidos no [artigo de energia e fiação no trabalho remoto](/sns-affiliate-loop/pt-br/2026/12/09/iteration-083-home-office-power/). E, para proteger os dados de trabalho, evacuar enquanto o sintoma está calmo, seguindo os passos do [artigo de backup](/sns-affiliate-loop/pt-br/2026/12/09/iteration-081-home-office-backup/), é seguro.

## Resumo

- A tela do código de parada se fotografa com a data e a operação anterior e se anota
- Pare a reinicialização automática e deixe os dumps `MEMORY.DMP` e `Minidump`
- Com o log de eventos e a nota de registro prontos, separe na ordem: driver, hardware, espaço livre

## Referências

- Suporte da Microsoft, «Troubleshooting Windows unexpected restarts and stop code errors»: [Página](https://support.microsoft.com/windows/resolving-blue-screen-errors-in-windows-60b01860-58f2-be66-7516-5c45a66ae3c6) (verificado em: 2026-12-15)
- Microsoft Learn, «Stop code error or bug check troubleshooting - Windows Client»: [Página](https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/stop-code-error-troubleshooting) (verificado em: 2026-12-15)
- Microsoft Learn, «Bug Check Code Reference - Windows drivers»: [Página](https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/bug-check-code-reference2) (verificado em: 2026-12-15)
