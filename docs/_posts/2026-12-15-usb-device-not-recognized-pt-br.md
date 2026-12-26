---
layout: post
title: "Quando o dispositivo USB nao e reconhecido — isolar a partir das portas e dos cabos"
description: "Quando o dispositivo USB nao e reconhecido, organize o procedimento: conferencia com outra porta e sem hub, troca de cabo, verificacao do estado no Gerenciador de Dispositivos e teste em outro PC."
category: device
translation_key: usb-device-not-recognized
lang: pt-BR
permalink: /pt-br/2026/12/15/usb-device-not-recognized/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56024.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB%E3%83%8F%E3%83%96&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Quando o dispositivo USB nao reage ao ser conectado, muitas vezes nao e defeito do aparelho: as causas frequentes sao a porta, o cabo ou o hub. Comece pelo diagnostico de menor esforco, como conectar direto em outra porta. Ver o estado no Gerenciador de Dispositivos facilita reduzir a causa.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Quando o dispositivo USB nao e reconhecido, veja em ordem: outra porta e conexao direta, troca de cabo, Gerenciador de Dispositivos e teste em outro PC">
<defs><marker id="arr52007" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Outra porta, direto</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52007)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Trocar cabo</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52007)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Ver dispositivo</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52007)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Testar em outro PC</text>
</svg>
<figcaption>Nao sao poucos os aparelhos que ficam instaveis via hub. Tente uma vez a conexao direta.</figcaption>
</figure>

## Tentar conectar direto em outra porta

Se esta usando um hub USB, retire-o e conecte direto na porta do proprio PC. Troque tambem para outra porta, como a de tras em vez da da frente. Confirme se o aparelho esta ligado e, se tiver chave, se esta na posicao on. O suporte de USB-C da Microsoft tambem orienta a conferencia com outra porta ou outro cabo. Ao reconectar, veja tambem a orientacao do conector e se ha sujeira acumulada.

## Tentar trocar o cabo

Cabos so de carga nao fazem comunicacao de dados e podem ser a causa do nao reconhecimento. Troque por um cabo com suporte a transferencia de dados. Se o cabo e longo demais ou rompeu no meio, compare com outro mais curto. Nos cabos USB-C, o suporte a velocidade de transferencia e saida de video varia por produto, portanto o mais seguro e testar com o cabo que veio com o aparelho. Se trocar o cabo resolve, o aparelho nao esta com defeito.

## Ver o estado no Gerenciador de Dispositivos

Abra o Gerenciador de Dispositivos e veja se o nome do aparelho aparece e se nao ha marca de aviso ou dispositivo desconhecido. Na pagina da Microsoft "Error codes in Device Manager in Windows" estao reunidas as causas e as contramedidas por codigo de erro. Se nao aparece na lista, reinicie o PC e reconecte. A atualizacao de drivers deve ser feita a partir da pagina oficial do fabricante, por seguranca.

## Diagnosticar pelos sintomas

| Sintoma | Lugar a suspeitar | O que conferir |
| --- | --- | --- |
| Nao reconhece so via hub | Hub e alimentacao | Retirar o hub e conectar direto |
| Carrega mas os dados nao aparecem | Cabo | Trocar por cabo com transferencia de dados |
| Marca de aviso aparece | Driver e codigo de erro | Confirmar o codigo no Gerenciador de Dispositivos |
| Nao reconhece em nenhum PC | Proprio aparelho | Considerar dano ou defeito no conector |

## Testar em outro PC antes de concluir

Conectando o mesmo aparelho em outro PC, da para separar se o problema e do PC ou do aparelho. Ao contrario, testar outro dispositivo USB no PC atual tambem e eficaz. Se nao reconhece em nenhum PC, considere dano no cabo ou no conector, ou defeito do aparelho. Contate o suporte do fabricante informando os passos testados e as mensagens de erro. Se o aparelho guarda dados, nao desmonte por conta propria; consulte.

## Resumo

- Retirar o hub e conectar direto em outra porta do PC
- Trocar por um cabo com suporte a transferencia de dados
- Conferir marcas de aviso e codigos de erro no Gerenciador de Dispositivos
- Se nao reconhece em outro PC, considerar defeito do aparelho e contatar o fabricante

Para a manutencao do PC, veja tambem o [artigo sobre manutencao do PC no trabalho remoto](/sns-affiliate-loop/pt-br/2026/12/09/iteration-079-home-office-pc-maintenance/); para avaliar PCs usados, o [artigo sobre PCs usados e Windows 11](/sns-affiliate-loop/pt-br/2026/12/09/iteration-066-used-pc-windows11/).

Leia tambem: Quando o dispositivo cai via hub USB — diagnostico retirando o hub e conectando direto, [Quando o carregamento do smartphone esta lento — separar por cabos, carregador e temperatura](/sns-affiliate-loop/pt-br/2026/12/15/smartphone-charging-slow/)

## Referências

- Suporte da Microsoft, «Fix USB-C problems in Windows»: [Pagina](https://support.microsoft.com/en-us/windows/hardware/usb/fix-usb-c-problems-in-windows) (verificado em: 2026-12-15)
- Suporte da Microsoft, «Error codes in Device Manager in Windows»: [Pagina](https://support.microsoft.com/en-us/windows/hardware/drivers/error-codes-in-device-manager-in-windows) (verificado em: 2026-12-15)
