---
layout: post
title: "O que confirmar antes de inicializar as configurações do microfone"
description: "Quando o microfone está ruim, antes de inicializar as configurações, reúne com base no suporte oficial da Microsoft e do Google: organizar o que se perde, anotar os sintomas, confirmar mudo e permissões, os itens a registrar, e a forma de voltar depois da inicialização."
category: device
translation_key: microphone-before-reset
lang: pt-BR
permalink: /pt-br/2026/12/15/microphone-before-reset/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52018.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%9E%E3%82%A4%E3%82%AF&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Quando o microfone fica ruim, a "inicialização das configurações" parece uma solução rápida. Porém, inicializar não é uma operação de voltar, e sim de substituir pelos valores padrão. Mudam até o dispositivo de entrada, o volume, as permissões por aplicativo e a ênfase do som, e às vezes as configurações se perdem sem consertar. Organizamos a partir do suporte oficial da Microsoft e do Google as confirmações que valem fazer antes de inicializar.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="A inicialização do microfone é feita depois de anotar os sintomas, registrar as configurações e separar a causa, e por último volta as configurações">
<defs><marker id="arr-microphone-before-reset" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Anotar sintomas</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-before-reset)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Registrar configurações</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-before-reset)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Separar a causa</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-before-reset)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Inicializar e voltar</text>
</svg>
<figcaption>Deixe a inicialização para o fim e, antes, deixe os sintomas e as configurações.</figcaption>
</figure>

## Primeiro saiba o que se perde na inicialização

A "inicialização do microfone" não é uma só. São as configurações de som do Windows, as permissões de privacidade, o aplicativo de reunião, as permissões de sites do navegador, o driver e o próprio aparelho, como o headset. Se a camada difere, o lugar de consertar também muda. O troubleshooting da Microsoft também separa em estágios: ênfase de som, aparelho padrão, serviço de áudio, driver. A inicialização do próprio aparelho está organizada no [artigo do que confirmar antes de inicializar as configurações do headset](/sns-affiliate-loop/pt-br/2026/12/15/headset-before-reset/).

## Anote os sintomas e os aplicativos em uso

Antes de inicializar, deixe em uma linha: desde quando, em qual aplicativo e o que acontece. Conforme seja não gravar, o outro não ouvir, volume baixo ou cortar, muda o lugar a ver. Se é só na reunião por vídeo, o aplicativo ou o navegador; se acontece em qualquer lugar, suspeite do Windows ou do aparelho. Com a anotação, depois dá para comparar nas mesmas condições.

## Separe antes de inicializar

Primeiro, confirme se o microfone não está no mudo. A Microsoft também cita o mudo primeiro. Em seguida, em "Configurações" → "Sistema" → "Som", escolha o dispositivo de entrada e confirme a gravação e a reprodução no "teste do microfone" das propriedades. Se o volume de entrada está baixo, ajuste com o controle. Se mesmo assim não resolve, desligue a ênfase de som e veja também se "uso do dispositivo" está ativo.

Veja também as permissões. Em "Configurações" → "Privacidade e segurança" → "Microfone", confirme se estão ligados "acesso ao microfone", "permitir que aplicativos acessem o microfone" e o interruptor do aplicativo a usar. Os aplicativos de área de trabalho não aparecem na lista, então se controla por "permitir que aplicativos de área de trabalho acessem o microfone". Se usa a reunião no navegador, em "Configurações" → "Privacidade e segurança" → "Configurações do site" → "Microfone" do Chrome, confirme a permissão do site alvo e o microfone padrão.

## Configurações que vale registrar

Deixe em nota ou foto só os itens que quer voltar.

| Camada | O que muda com a inicialização | Onde registrar |
| --- | --- | --- |
| Som do Windows | Dispositivo de entrada padrão, volume de entrada, ênfase de som | "Configurações" → "Sistema" → "Som" |
| Privacidade do Windows | Acesso ao microfone, permissões por aplicativo | "Configurações" → "Privacidade e segurança" → "Microfone" |
| Aplicativo de reunião | Dispositivo de entrada, mudo, supressão de ruído | Configurações de áudio de cada aplicativo |
| Navegador | Permissões por site, microfone padrão | "Configurações do site" → "Microfone" do Chrome |
| O próprio aparelho | Emparelhamento, configurações de som do corpo | Manual do fabricante |

Os itens do corpo diferem por modelo, então confirme no manual.

## A ordem de inicializar e a forma de voltar

Primeiro, volte o que dá para voltar sem inicializar. Se desligou a ênfase, o valor original; se desligou a permissão, ligar de novo; se apagou a exceção do navegador, permitir de novo. Para reinstalar o driver, abra no gerenciador de dispositivos "controladores de som, vídeo e jogos" e execute "desinstalar dispositivo" do alvo. Marcando "tentar remover o driver deste dispositivo" e reiniciando, o Windows tenta reinstalar. Se não voltar, execute "examinar alterações de hardware".

Se a má condição continua, reinicie serviços como o "Windows Audio" e o "Windows Audio Endpoint Builder". Se piorou após a atualização, também é possível reverter o driver.

Depois de inicializar, reinsira na ordem: dispositivo de entrada, volume, ênfase de som, microfone do aplicativo, permissões de sites, e confirme com gravação de teste. Se não resolver, separe com [a ordem de confirmação quando o microfone não é reconhecido](/sns-affiliate-loop/pt-br/2026/12/15/microphone-not-detected/) e [a checagem de áudio de reunião por vídeo](/sns-affiliate-loop/pt-br/2026/12/11/iteration-144-web-meeting-audio-check/).

## Resumo

- A "inicialização" é por camada: pense separando Windows, aplicativo, navegador, driver e aparelho
- Antes de inicializar, anote os sintomas e confirme mudo, dispositivo de entrada padrão, permissões e ênfase de som
- Registre as configurações que quer voltar antes de inicializar, e faça a reinserção das configurações e a gravação de teste em conjunto

Leia também: [O que confirmar antes de inicializar as configurações do monitor](/sns-affiliate-loop/pt-br/2026/12/15/monitor-before-reset/)

## Referências

- Suporte da Microsoft, «Fix microphone problems»: [Página](https://support.microsoft.com/en-us/windows/hardware/drivers/fix-microphone-problems) (verificado em: 2026-12-15)
- Suporte da Microsoft, «Windows camera, microphone, and privacy»: [Página](https://support.microsoft.com/en-us/windows/windows-camera-microphone-and-privacy-a83257bc-e990-d54a-d212-b5e41beba857) (verificado em: 2026-12-15)
- Suporte da Microsoft, «Fix sound or audio problems in Windows»: [Página](https://support.microsoft.com/en-us/windows/fix-sound-or-audio-problems-in-windows-73025246-b61c-40fb-671a-2535c7cd56c8) (verificado em: 2026-12-15)
- Ajuda do Google Chrome, «Use your camera and microphone in Chrome»: [Página](https://support.google.com/chrome/answer/2693767) (verificado em: 2026-12-15)
