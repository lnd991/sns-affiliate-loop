---
layout: post
title: "Quando o microfone do headset não é usado — confirme a partir do dispositivo de entrada"
description: "Quando o microfone do headset não é usado, organize os passos para separar a causa na ordem: dispositivo de entrada do sistema, configurações de privacidade do microfone, permissões de aplicativo e navegador, e interruptor de mudo e conexão."
category: device
translation_key: iteration-149-device-headset-mic-not-used
lang: pt-BR
permalink: /pt-br/2026/12/15/iteration-149-device-headset-mic-not-used/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51005.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=device%20headset%20mic%20not%20used&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Quando você está de headset e a voz não chega, a causa não é necessariamente falha do aparelho. Muitas vezes é uma das três: outro microfone foi escolhido, a permissão não foi dada ou ficou algum mudo. Confirme na ordem de menor esforço.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Quando o microfone não é usado, confirme na ordem: dispositivo de entrada, permissão do sistema, permissão do aplicativo, mudo e conexão">
<defs><marker id="arr149" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Dispositivo de entrada</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr149)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Permissão do SO</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr149)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Permissão do app</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr149)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Mudo e conexão</text>
</svg>
<figcaption>Confirmando de cima para baixo, fica mais fácil achar o ponto a consertar.</figcaption>
</figure>

## Veja a escolha do dispositivo de entrada

Primeiro, veja o que está escolhido como microfone. No Windows é "Configurações" → "Sistema" → "Som" → "Entrada". Pode estar escolhido o microfone embutido do monitor ou da webcam. Como o aplicativo de reunião também tem configuração própria de microfone, ajuste tanto o sistema operacional quanto o aplicativo para o headset. Na ajuda do Google Meet, a escolha do microfone certo também é citada como primeira confirmação.

## Confirme a permissão de microfone do sistema

No Windows, abra "Configurações" → "Privacidade e segurança" → "Microfone" e confirme "acesso ao microfone", "permitir que os aplicativos acessem o microfone" e o interruptor individual do aplicativo a usar. Os aplicativos de área de trabalho que não estão na lista são controlados por "permitir que aplicativos de área de trabalho acessem o microfone". Em uso, o ícone de microfone aparece na barra de tarefas. No Edge, também é precisa a permissão por site.

## Confirme as permissões do navegador e dos sites

No Chrome, em "Configurações" → "Privacidade e segurança" → "Configurações do site" → "Microfone", confirme o estado das permissões e o microfone padrão. O Meet explica que a permissão é necessária nas três camadas: o próprio Meet, o navegador e o sistema. Quando não reflete, reinicie o Chrome com `chrome://restart` e entre de novo.

## Confirme o mudo e a conexão

Desfaça o interruptor de mudo no cabo e o mudo do lado do serviço de reunião. No Bluetooth, veja se está ligado e se está conectado ao dispositivo de áudio certo. A entrada de microfone com fio é normalmente o conector rosa. Também são eficazes as separações como mudar para outra porta USB ou tirar o hub.

## Separando pelos sintomas

| Sintoma | Suspeitar de | O que confirmar |
| --- | --- | --- |
| O medidor não se move | Dispositivo de entrada | Escolher o mesmo aparelho no sistema e no aplicativo |
| Funciona em outro aplicativo | Permissões do site | Permissões do navegador e do Meet |
| Parou de funcionar de repente | Mudo e conexão | Interruptor, Bluetooth, reinicialização |
| Não funciona em nenhum aplicativo | Driver e aparelho | Outra porta, outro PC, fabricante |

Se não resolver até aqui, confirme se o dispositivo de gravação não está desativado e se o driver está atualizado e, por último, consulte o suporte do fabricante.

## Resumo

- Confirme o dispositivo de entrada tanto no sistema quanto no aplicativo de reunião
- Confirme a permissão do microfone e a permissão por site do navegador
- Desfaça o interruptor de mudo, a conexão Bluetooth e o mudo do aplicativo
- Quando não resolve, estreite o lugar a suspeitar pelos sintomas e, por último, contate o fabricante

Para a escolha do microfone, consulte também o [artigo da escolha de headset para trabalho em casa](/sns-affiliate-loop/pt-br/2026/12/09/iteration-098-home-office-headset/); para a separação da dificuldade de escuta, a [checagem de áudio de reunião por vídeo](/sns-affiliate-loop/pt-br/2026/12/11/iteration-144-web-meeting-audio-check/); e para a confirmação do lado do PC, a [confirmação antes de introduzir o microfone de PC](/sns-affiliate-loop/pt-br/2026/12/11/pc-microphone-checklist/).

Leia também: [Quando o scanner não digitaliza — confirme na ordem: energia, conexão e aplicativo](/sns-affiliate-loop/pt-br/2026/12/15/scanner-wont-scan/), [Quando o mouse corta ou o cursor pula — confirme a partir da conexão e das configurações](/sns-affiliate-loop/pt-br/2026/12/15/mouse-disconnects/), [Quando só um lado do fone se ouve — confirme a partir do encaixe e do equilíbrio entre os lados](/sns-affiliate-loop/pt-br/2026/12/15/headset-one-ear/), Quando os gestos do touchpad não funcionam — confirme em ordem, da ligação e desligamento das configurações até o driver, [Quando a saída de som troca sozinha — confirme a partir do dispositivo padrão e da escolha do aplicativo](/sns-affiliate-loop/pt-br/2026/12/15/audio-output-device-switch/), Quando o PC demora a ligar — confirme em ordem, dos aplicativos de inicialização até o boot limpo

## Referências

- Ajuda do Google Meet, «Fix audio issues in Google Meet»: [Página](https://support.google.com/meet/answer/10620276) (verificado em: 2026-12-15)
- Ajuda do Google Chrome, «Use your camera and microphone in Chrome»: [Página](https://support.google.com/chrome/answer/2693767) (verificado em: 2026-12-15)
- Suporte da Microsoft, «Windows camera, microphone, and privacy»: [Página](https://support.microsoft.com/en-us/windows/windows-camera-microphone-and-privacy-a83257bc-e990-d54a-d212-b5e41beba857) (verificado em: 2026-12-15)
- Suporte da Microsoft, «Fix sound or audio problems in Windows»: [Página](https://support.microsoft.com/en-us/windows/fix-sound-or-audio-problems-in-windows-73025246-b61c-40fb-671a-2535c7cd56c8) (verificado em: 2026-12-15)
