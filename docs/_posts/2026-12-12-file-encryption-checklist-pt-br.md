---
layout: post
title: "Verificação de criptografia de arquivos e dispositivos de trabalho"
description: "Para proteger o conteúdo caso um notebook ou pendrive seja perdido ou roubado, este guia resume os passos para confirmar em ordem: criptografia de todo o dispositivo, criptografia de arquivo individual, armazenamento da chave de recuperação, forma de enviar ao cliente e o que a criptografia não consegue prevenir."
category: business
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-845.svg
translation_key: file-encryption-checklist
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E6%9A%97%E5%8F%B7%E5%8C%96%20USB%E3%83%A1%E3%83%A2%E3%83%AA&tag=loopbg-22"
affiliate_advertiser: "Amazon"
lang: pt-BR
permalink: /pt-br/2026/12-12/file-encryption-checklist/
---

No trabalho remoto ou em trabalhos paralelos, materiais de clientes, faturas e arquivos de projetos em andamento tendem a se concentrar em um único notebook ou pendrive. A criptografia serve para proteger o conteúdo quando o dispositivo é perdido ou roubado, mas não substitui a verificação de backup ou de compartilhamento.

### 1. Confira a criptografia de todo o dispositivo

No Windows, "BitLocker" ou "Criptografia de dispositivo"; no Mac, "FileVault" são funções que criptografam todo o disco. Confira na tela de configurações se está ativado e se a criptografia foi concluída. A Microsoft recomenda fazer backup da chave de recuperação ao ativar o BitLocker. A chave de recuperação é um número de 48 dígitos e, sem ela, pode não ser possível acessar a unidade.

### 2. Guarde a chave de recuperação e a senha fora do dispositivo

Se você guardar a chave de recuperação apenas dentro do dispositivo criptografado, não conseguirá recuperá-la quando precisar. Saiba onde está salva: conta Microsoft, conta de trabalho ou da escola, papel impresso, pendrive etc., e também guarde uma cópia no gerenciador de senhas. Teste se consegue recuperá-la antes de precisar.

### 3. Use a criptografia de arquivo individual de forma diferenciada

Ao enviar por e-mail ou colocar em mídia externa, use arquivos de arquivo criptografados com senha (7-Zip etc.) ou contêineres criptografados (VeraCrypt etc.). A senha é um tipo de frase secreta, longas como frases, que são fáceis de lembrar e difíceis de adivinhar, em vez de palavras curtas. A IPA recomenda misturar maiúsculas, minúsculas, números e símbolos com pelo menos 10 caracteres e não reutilizá-las. Dependendo da ferramenta, o nome do arquivo pode não ficar oculto, então confira se o conteúdo e o nome estão protegidos.

### 4. Confira o armazenamento em nuvem e o pendrive

No armazenamento em nuvem, não apenas a criptografia ao armazenar, mas também o escopo, as permissões e o prazo de validade dos links de compartilhamento. Para arquivos de alta confidencialidade, criptografe você mesmo antes do upload para reduzir danos se as configurações de compartilhamento forem feitas incorretamente. Para pendrives, use o tipo criptografado ou um com contêiner criptografado, e não conecte mídias cujo proprietário não se conhece. A IPA também alerta sobre o cuidado com o manuseio de mídias externas.

### 5. Ao enviar para o cliente

Envie arquivos criptografados por e-mail ou nuvem e transmita a senha por um caminho separado, como telefone, chat ou SMS. Não coloque o arquivo e a senha no mesmo e-mail. Confronte o nome, o nome da empresa e o endereço de e-mail do destinatário e defina um prazo de validade para os links. Peça para o destinatário confirmar se abriu e solicite a exclusão de cópias desnecessárias. Os procedimentos para lidar com informações do cliente e dados pessoais estão resumidos nos procedimentos de verificação ao lidar com informações do cliente e dados pessoais no trabalho remoto.

### 6. O que a criptografia não consegue proteger

A criptografia é um mecanismo que dificulta a leitura de um dispositivo desligado ou de um disco roubado. Ela não funciona com a tela conectada, malware ou keylogger, senhas fracas, phishing. Cópias de texto simples podem permanecer em e-mails enviados, arquivos temporários, downloads, pastas de sincronização e backups. Não confie apenas na criptografia: combine com bloqueio de tela, atualizações e autenticação de múltiplos fatores.

### 7. Antes de descartar ou vender

Faça backup dos dados necessários, saia da conta e, em seguida, siga os procedimentos oficiais do fabricante ou do SO para redefinição ou descarte. Mesmo que esteja criptografado, não venda como está; execute o procedimento de exclusão dos dados. Para o fluxo detalhado, consulte Descarte seguro de informações e revogação de compartilhamento no trabalho remoto.

## Resumo

- Confirme se o BitLocker/FileVault do dispositivo está ativado e guarde a chave de recuperação fora do dispositivo
- Ao enviar arquivos, criptografe e transmita a senha por um caminho separado
- Confira o escopo de compartilhamento da nuvem e o proprietário do pendrive
- Liste as rotas de vazamento que a criptografia não consegue impedir
- No descarte ou venda, execute os procedimentos de backup e redefinição

## Referências

- Microsoft, "Visão geral do BitLocker": [página](https://support.microsoft.com/ja-jp/windows/security/encryption/bitlocker-overview) (verificado em: 2026-12-12)
- Microsoft, "Encontrar a chave de recuperação do BitLocker": [página](https://support.microsoft.com/ja-jp/windows/security/encryption/find-your-bitlocker-recovery-key) (verificado em: 2026-12-12)
- Apple, "Visão geral do FileVault": [página](https://support.apple.com/ja-jp/guide/deployment/dep82064ec40/web) (verificado em: 2026-12-12)
- IPA (Organização Nacional de Avaliação de Produtos do Japão), "Contramedidas de segurança da informação no dia a dia": [página](https://www.ipa.go.jp/security/anshin/measures/everyday.html) (verificado em: 2026-12-12)
- Comissão de Proteção de Dados Pessoais (Japão), "Pontos de atenção sobre vazamentos de dados pessoais relacionados ao teletrabalho": [página](https://www.ppc.go.jp/news/careful_information/telework/) (verificado em: 2026-12-12)
