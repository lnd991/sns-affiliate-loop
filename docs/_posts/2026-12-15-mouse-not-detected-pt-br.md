---
layout: post
title: "Ordem de verificacao quando o mouse nao e reconhecido — separe conexao, pareamento e driver em etapas"
description: "Quando o mouse nao responde ou nao e reconhecido, este artigo organiza a ordem de verificacao — porta USB e cabo, pareamento sem fio, gerenciador de dispositivos e teste em outro PC — com base nas informacoes de suporte da Microsoft."
category: device
translation_key: mouse-not-detected
lang: pt-BR
permalink: /pt-br/2026/12/15/mouse-not-detected/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56021.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=mouse%20not%20detected&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Quando o mouse nao responde, a causa nao esta necessariamente no proprio mouse. Muitas vezes o problema esta parado em um destes pontos: alimentacao, porta USB, hub, pilhas, pareamento ou driver. Aqui, com base nas informacoes de suporte da Microsoft, organizamos a ordem de verificacao, comecando pelo que da menos trabalho.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Quando o mouse nao e reconhecido, verifique na ordem: conexao e alimentacao, pareamento, driver e teste em outro PC">
<defs><marker id="arr-mouse-not-detected" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Conexao e alimentacao</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Pareamento</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Driver</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Testar em outro PC</text>
</svg>
<figcaption>Verifique da esquerda para a direita e, ao encontrar a causa, corrija aquele ponto.</figcaption>
</figure>

## Primeiro, separe os sintomas

Mesmo que se resuma a "nao e reconhecido", o lugar a observar muda conforme o sintoma.

| Sintoma | O que suspeitar | Primeira acao |
| --- | --- | --- |
| Nem o LED acende | Alimentacao, cabo, pilhas | Ligar em outra porta diretamente e trocar as pilhas |
| O LED acende, mas o cursor nao aparece | Reconhecimento, driver | Verificar o Gerenciador de Dispositivos |
| So o mouse Bluetooth nao conecta | Pareamento | Remover uma vez e adicionar novamente |
| Funciona em outro PC | Lado do PC | Verificar porta e driver |

## Verificar a conexao e a alimentacao

Primeiro, veja se a eletricao chega e se o dispositivo e detectado como equipamento USB. No suporte da Microsoft tambem e indicado o metodo de desconectar o cabo USB, esperar um pouco para o driver ser liberado e reconectar.

- Esperar cerca de 10 segundos antes de reconectar
- Testar outra porta USB (frontal, traseira, USB 2.0 e 3.0)
- Retirar o hub e ligar diretamente; se usar hub, confirmar a alimentacao dele
- Verificar danos no cabo, pilhas gastas, carga insuficiente, interruptor de energia na parte de baixo e sujeira no sensor

## Verificar a conexao sem fio

Desconecte o receptor por 10 segundos e reconecte. Se houver botao de reset no receptor ou na parte de baixo do mouse, pressione-o. No Bluetooth, confirme se esta ativado em "Configuracoes > Bluetooth e dispositivos" e, se nao aparecer na lista, mude a deteccao de dispositivos para "Avancado". Se ainda nao funcionar, use "Remover dispositivo" e adicione novamente. Se o proprio Bluetooth parecer suspeito, execute a solucao de problemas e atualize o driver do adaptador.

## Verificar o estado no Gerenciador de Dispositivos

Quando o cursor nao aparece, clique com o botao direito no menu Iniciar, abra o Gerenciador de Dispositivos e veja "Mouses e outros dispositivos apontadores", "Dispositivos de Interface Humana (HID)" e "Controladores USB (Barramento Serial Universal)". Nos itens com marca de alerta, leia o codigo em "Estado do dispositivo".

- Codigo 10: nao consegue iniciar → atualizar o driver
- Codigo 28: driver nao instalado → remover e verificar novamente o hardware
- Codigo 43: parou por reportar um problema → reinstalar
- Codigo 22: desativado → ativar

Atualize o driver por "Atualizar driver" ou pelo Windows Update e, se nao melhorar, desinstale e execute "Verificar alteracoes de hardware". Se o mesmo sintoma ocorrer com dispositivos USB em geral, confira primeiro [o artigo sobre quando dispositivos USB nao sao reconhecidos](/sns-affiliate-loop/pt-br/2026/12/15/usb-device-not-recognized/).

## Separar com outro PC e outro mouse

Teste o mesmo mouse em outro PC. Se nao funcionar la tambem, o problema e o mouse; se funcionar, e o lado do PC. Ao contrario, teste outro mouse no PC atual: se funcionar, o problema e o mouse original; se nao funcionar, e o lado do PC. Se o cursor aparece mas corta ou pula, verifique em "Configuracoes > Bluetooth e dispositivos > Mouse" a velocidade do ponteiro e a "Aumentar a precisao do ponteiro"; para mais detalhes, veja [o artigo sobre quando o mouse desconecta](/sns-affiliate-loop/pt-br/2026/12/15/mouse-disconnects/). Se o teclado tambem nao responde, veja tambem o artigo sobre quando o teclado nao e reconhecido.

## Resumo

- Verifique primeiro a alimentacao e a conexao USB, testando na ordem: porta, sem hub, pilhas
- No sem fio, veja reconexao do receptor, reset e novo pareamento
- Use os codigos do Gerenciador de Dispositivos para decidir entre driver ou desativacao
- Compare com outro PC e outro mouse para separar o aparelho do lado do PC
- Antes de contatar o suporte, anote o sintoma, o que ja tentou e os codigos de erro

Leia tambem: [Ordem de verificacao quando o microfone nao e reconhecido — separando entrada, permissoes, aplicativos e drivers em etapas](/sns-affiliate-loop/pt-br/2026/12/15/microphone-not-detected/)

## Referências

- Suporte da Microsoft, "Mouse and keyboard problems in Windows": [Pagina](https://support.microsoft.com/en-us/windows/hardware/input-devices/mouse-and-keyboard-problems-in-windows) (verificado em: 2026-12-15)
- Suporte da Microsoft, "Change mouse settings": [Pagina](https://support.microsoft.com/en-us/windows/hardware/input-devices/change-mouse-settings) (verificado em: 2026-12-15)
- Suporte da Microsoft, "Error codes in Device Manager in Windows": [Pagina](https://support.microsoft.com/en-us/windows/hardware/drivers/error-codes-in-device-manager-in-windows) (verificado em: 2026-12-15)
- Suporte da Microsoft, "Fix Bluetooth problems in Windows": [Pagina](https://support.microsoft.com/en-us/windows/hardware/bluetooth/fix-bluetooth-problems-in-windows) (verificado em: 2026-12-15)
