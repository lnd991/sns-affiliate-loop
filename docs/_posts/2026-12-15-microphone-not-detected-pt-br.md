---
layout: post
title: "Ordem de confirmação quando o microfone não é reconhecido — separar na ordem: entrada, permissões, aplicativo e driver"
description: "Quando o microfone não é reconhecido, reúne com base no suporte oficial da Microsoft e do Google os passos para confirmar na ordem: conexão e entrada, permissão de microfone do Windows, permissões de aplicativo e navegador, e driver e separação em outro PC."
category: device
translation_key: microphone-not-detected
lang: pt-BR
permalink: /pt-br/2026/12/15/microphone-not-detected/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52005.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=microphone%20not%20detected&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Mesmo dizendo "o microfone não é reconhecido", o lugar a ver muda entre: nem aparece na lista, aparece mas o medidor não se move, ou só um aplicativo não funciona. Antes de trocar de aparelho, separando na ordem conexão, permissões do Windows, aplicativo e driver, acha-se o ponto que se conserta. Organizamos seguindo o suporte oficial da Microsoft e do Google.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Quando o microfone não é reconhecido, confirme na ordem: conexão e entrada, permissões do Windows, aplicativo e navegador, driver e outro PC">
<defs><marker id="arr-microphone-not-detected" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Conexão e entrada</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-not-detected)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Permissão do Windows</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-not-detected)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. App e navegador</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-not-detected)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Driver e outro PC</text>
</svg>
<figcaption>Confirme da esquerda para a direita e, ao achar o problema, conserte aquele ponto.</figcaption>
</figure>

## Separe os sintomas em 4

Separe o seu estado na tabela seguinte.

| Sintoma | Suspeitar de | O que ver primeiro |
| --- | --- | --- |
| Não aparece na lista de dispositivos de entrada | Conexão e driver | Porta, cabo, gerenciador de dispositivos |
| Aparece, mas o medidor não se move | Entrada padrão e mudo | Escolha do dispositivo de entrada e volume |
| Só um aplicativo não funciona | Permissões de aplicativo e navegador | Configurações do app, permissões por site |
| Funciona em outro PC | Configurações do PC | Permissões e driver do Windows |

## Confirme a conexão e a entrada

Primeiro, veja se o microfone está conectado corretamente. Se usa hub USB, tire o hub e conecte direto em outra porta USB do corpo do PC. No terminal de 3,5 mm, conforme a orientação da Microsoft, o rosa é entrada de microfone e o verde é saída de áudio. No adaptador de conversão USB-C, confirme também se é compatível com áudio. No microfone Bluetooth, reveja o emparelhamento e a conexão.

Em seguida, confirme a entrada do Windows. Em "Configurações" → "Sistema" → "Som" → "Entrada", escolha o dispositivo e veja no teste do microfone se a voz reflete no medidor. Às vezes resolve só trocar o microfone escolhido. Para a separação por tipo de conexão, também ajuda [a ordem de confirmação quando o headset não é reconhecido](/sns-affiliate-loop/pt-br/2026/12/15/headset-not-detected/).

## Confirme a permissão de microfone do Windows

Se não aparece na lista, suspeite também das permissões do Windows. A Microsoft orienta que, quando o microfone não é detectado após a atualização, é necessária a permissão aos aplicativos. Em "Configurações" → "Privacidade e segurança" → "Microfone", confirme se estão ligados os itens seguintes.

- "Acesso ao microfone"
- "Permitir que aplicativos acessem o microfone"
- O interruptor individual do aplicativo a usar

Os aplicativos de área de trabalho não aparecem na lista, então se controla por "permitir que aplicativos de área de trabalho acessem o microfone". Se o microfone é da webcam, às vezes também é precisa a permissão de "câmera" no mesmo lugar.

## Confirme as permissões do aplicativo e do navegador

Mesmo permitido no Windows, se o aplicativo não tem permissão, não funciona. Nas configurações do aplicativo de reunião, veja se a entrada é o microfone desejado e se não está no mudo. Desfaça também o interruptor de mudo do headset e o mudo do lado do serviço.

Se usa o serviço de reunião no navegador, também é precisa a permissão por site. No Chrome, em "Configurações" → "Privacidade e segurança" → "Configurações do site" → "Microfone", confirme a permissão do site alvo e o microfone padrão. No Microsoft Edge também, além da permissão do Windows, é precisa a permissão por site. Quando não reflete, reinicie o navegador ou o PC. A ideia da entrada do lado do aplicativo também é tratada em [quando o microfone do headset não é usado](/sns-affiliate-loop/pt-br/2026/12/15/iteration-149-device-headset-mic-not-used/).

## Separe pelo driver e por outro PC

Se não resolve até aqui, reinstale o driver. No gerenciador de dispositivos, expanda "controladores de som, vídeo e jogos", clique com o botão direito no dispositivo de áudio e escolha "desinstalar dispositivo". Marque "tentar remover o driver deste dispositivo", execute e reinicie o PC. Se não reinstala, execute "ação" → "examinar alterações de hardware" e atualize com "atualizar driver".

Se mesmo assim não, teste o mesmo microfone em outro PC. Se é reconhecido no outro, é do lado do PC; se não em nenhum, é problema do microfone. Comunique ao suporte do fabricante os passos testados e as mensagens de erro. Para a confirmação antes de trocar, também ajuda [a confirmação antes de introduzir o microfone de PC](/sns-affiliate-loop/pt-br/2026/12/11/pc-microphone-checklist/).

## Resumo

- Separe o lugar a ver conforme nem aparece na lista ou aparece sem mover o medidor
- Tire o hub e ligue direto, confirme o terminal rosa de microfone e a entrada padrão
- Veja tanto a permissão do Windows quanto a do aplicativo e por site
- Reinstale o driver e separe com outro PC e outro microfone

## Referências

- Suporte da Microsoft, «Fix microphone problems»: [Página](https://support.microsoft.com/en-us/windows/hardware/drivers/fix-microphone-problems) (verificado em: 2026-12-15)
- Suporte da Microsoft, «Windows camera, microphone, and privacy»: [Página](https://support.microsoft.com/en-us/windows/windows-camera-microphone-and-privacy-a83257bc-e990-d54a-d212-b5e41beba857) (verificado em: 2026-12-15)
- Suporte da Microsoft, «Fix sound or audio problems in Windows»: [Página](https://support.microsoft.com/en-us/windows/fix-sound-or-audio-problems-in-windows-73025246-b61c-40fb-671a-2535c7cd56c8) (verificado em: 2026-12-15)
- Ajuda do Google Chrome, «Use your camera and microphone in Chrome»: [Página](https://support.google.com/chrome/answer/2693767) (verificado em: 2026-12-15)
