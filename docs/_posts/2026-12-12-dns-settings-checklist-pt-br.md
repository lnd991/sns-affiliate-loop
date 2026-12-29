---
layout: post
title: "Verificação de configurações de DNS quando o site não abre ou está lento"
description: "Quando um site específico não abre, a conexão falha após trocar o Wi-Fi ou apenas a primeira exibição está lenta, este guia resume os passos para suspeitar do DNS, desde o registro do valor atual, comparação via nslookup, exclusão de cache, alteração temporária de DNS e retorno ao estado original."
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-926.svg
translation_key: dns-settings-checklist
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B0CDWRJ32Q/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
lang: pt-BR
permalink: /pt-br/2026/12/12/dns-settings-checklist/
---

Quando um site não abre ou está lento, não é recomendável mudar o DNS imediatamente. O DNS é o mecanismo que converte nomes de domínio em endereços IP. Antes de tudo, separe as causas: se é DNS, conexão ou o próprio site.

## Sintomas que indicam suspeita de DNS

- Um único site não abre: possibilidade de falha nesse site ou de cache. Se os outros abrem, suspeite do próprio site.
- Nenhum site abre: pode ser o DNS do terminal, do roteador ou da conexão.
- Logo após trocar o Wi-Fi: influência da configuração de DNS por conexão ou da VPN.
- Apenas a primeira exibição está lenta: possibilidade de resolução de nome ou cache.
- O conteúdo está pesado: suspeite também da conexão ou do servidor. Para a forma de medir, consulte Lista de verificação prévia para medição de velocidade da rede doméstica.

## Confira a configuração atual do DNS

No Windows, execute `ipconfig /all` no prompt de comando e veja "Servidores de DNS". Também pode ser confirmado em "Configurações" > "Rede e Internet" > adaptador > "Atribuição de servidor DNS", e com o PowerShell `Get-DnsClientServerAddress`.

No macOS, "Configurações do Sistema" > "Rede" > serviço > "Avançado" > "DNS".

Registre o valor junto com uma captura de tela. Se estiver configurado manualmente, com VPN ou com o "DNS seguro" do navegador, pode ser sobrescrito.

## Qual tem prioridade: roteador ou SO?

Normalmente, o DNS especificado manualmente no terminal tem prioridade sobre o DNS fornecido pelo roteador. A configuração do roteador afeta todos os terminais, e a VPN ou o DoH (DNS over HTTPS) do navegador podem sobrescrever ainda mais. Altere um local de cada vez e registre. Do lado do roteador, consulte também a Lista de verificação prévia antes de alterar as configurações de DNS do roteador.

## Compare com o nslookup

Com `nslookup example.com`, consulte o DNS atual e, com `nslookup example.com 8.8.8.8`, compare com outro DNS.

- Ambos iguais: o DNS não é necessariamente a causa.
- Falha apenas no atual: problema do DNS atual ou do rote.
- Ambos falham: possibilidade do domínio ou do lado da conexão.
- Sempre lento: a resolução de nomes está lenta.

Registre as mensagens de erro (timed out, Nonexistent domain etc.).

## Altere temporariamente para um DNS público

Existe o método de tentar com 8.8.8.8 ou 1.1.1.1 para a separação de causas. Registre o valor original e tente em um único terminal. Se abrir, é altamente provável que o DNS seja a causa, mas antes de continuar usando, confirme a política de privacidade do provedor e o impacto em sistemas internos, e-mail e VPN, e retorne ao estado original após o uso.

## Exclua o cache de DNS

No Windows, exclua com `ipconfig /flushdns` e confira com `ipconfig /displaydns`. No macOS, reconecte a rede após a alteração das configurações ou reinicie e confira.

## Confirme antes de alterar

- O que você quer corrigir?
- O valor antes da alteração e o método de retorno
- O alcance dos terminais afetados
- A configuração recomendada pelo provedor
- O impacto em sistemas internos, e-mail e VPN

Alterar apenas porque "parece que ficará mais rápido" sem um objetivo claro dificulta rastrear a causa.

## Cuidados de segurança

O DoH criptografa as consultas via HTTPS, evitando a interceptação. Porém, se o DoH exclusivo do navegador for usado, parece que as configurações de DNS do SO não estão valendo. Como o nome consultado é passado para o DNS público, leia a explicação do provedor sobre o tratamento dos registros. Também é importante não instalar ferramentas de "aceleração de DNS" facilmente.

## Pode ser uma falha do lado do site ou do provedor

Se for apenas um site, confira as informações de falha desse site e teste com outra conexão, como compartilhamento de rede móvel. Se nenhum abrir, confira as informações de falha do provedor e reinicie o roteador apenas uma vez. Em vez de repetir a inicialização, registre os resultados da separação de causas e consulte.

## Resumo

- Separe se é DNS com base nos sintomas
- Registre o valor atual antes de alterar
- Compare com outro DNS via nslookup
- Retorne a alteração temporária ao estado original
- Atenção à sobrescrita pelo DoH e pela VPN

## Referências

- JPNIC, "O que é DNS": [página](https://www.nic.ad.jp/ja/basics/beginners/dns.html) (verificado em: 2026-12-12)
- Apple, "Alterar as configurações de 'DNS' no Mac": [página](https://support.apple.com/ja-jp/guide/mac-help/mh14127/mac) (verificado em: 2026-12-12)
- Microsoft, "ipconfig": [página](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/ipconfig) (verificado em: 2026-12-12)
- Microsoft, "nslookup": [página](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/nslookup) (verificado em: 2026-12-12)
- Microsoft, "Get-DnsClientServerAddress": [página](https://learn.microsoft.com/ja-jp/powershell/module/dnsclient/get-dnsclientserveraddress) (verificado em: 2026-12-12)
- Microsoft, "Proteger o cliente DNS via HTTPS (DoH) no Windows Server 2022": [página](https://learn.microsoft.com/ja-jp/windows-server/networking/dns/doh-client-support) (verificado em: 2026-12-12)
