---
layout: post
title: "Checklist de teste de restauração de backups"
description: "Para proteger os dados do PC e da nuvem, verifique o escopo do backup, o destino de armazenamento, a frequência, as gerações, o teste de restauração, as chaves, os registros e as melhorias em caso de falha."
category: device
date: 2026-12-12 00:00:00 +0900
translation_key: backup-restore-drill-checklist
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B08N4TY6RV/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
image: /assets/img/post-452.svg
lang: pt-BR
permalink: /pt-br/2026/12/12/backup-restore-drill-checklist/
---

Ter backup configurado e conseguir restaurar os dados necessários são coisas diferentes. No teste de restauração, volte os arquivos para outro local sem danificar os dados atuais, abra os arquivos e confirme o conteúdo e as permissões.

## Escopo e objetivos

| Item | O que verificar |
| --- | --- |
| Dados importantes | Onde estão: trabalho, faturas, contratos, qualificações, finanças domésticas, fotos, materiais de clientes, projetos em andamento, informações de recuperação de senhas |
| Dados excluídos | Deixe explícito o que não será copiado, o que é guardado em outro sistema e o que não pode ser obtido |
| Período tolerável de perda | Até que ponto precisa ser possível restaurar: logo após a alteração, 1 dia antes, 1 semana antes ou a versão final |
| Tempo de inatividade tolerável | Tempo aceitável para recuperar os dados e retomar o trabalho. Separe os números entre o que foi comprovado em testes e o que é exigido |
| Frequência de salvamento | Automático/manual, diário/semanal, a cada alteração, antes de enviar etc. Cobrir tanto a versão mais recente quanto gerações antigas |
| Período de retenção | Quantas gerações, dias ou meses manter. Tempo até perceber exclusões acidentais ou backups corrompidos |
| Destino de armazenamento | Dentro do PC, HD externo, NAS, nuvem, outro serviço. Um único incidente pode apagar tudo de uma vez? |

Na regra 3-2-1 para dados importantes apresentada pelo IPA (Information-technology Promotion Agency), mantenha 3 cópias dos dados, faça backup em 2 tipos de mídia diferentes e guarde 1 delas fora do local (off-site). Ou seja: 1 conjunto de dados em uso + 2 backups. Ajuste conforme os requisitos da sua organização e o risco tolerado.

## Verificação do estado do backup

1. Confirme a data e hora da última execução bem-sucedida, logs de falha, pastas incluídas, aplicativos incluídos, configurações de exclusão, capacidade e estado da execução automática.
2. Diferencie se o backup foi apenas "executado" ou se está de fato "restaurável". Não pare no sucesso registrado no log.
3. Verifique se a versão mais recente e uma geração um pouco mais antiga conseguem ser lidas. Veja se você está preparado para exclusões acidentais e arquivos corrompidos.
4. Se houver criptografia, confirme onde ficam e como obter a chave de recuperação, a senha e os códigos de recuperação. Evite o estado em que a chave também só existe na mesma mídia que pode ser perdida.
5. Confirme as configurações de compartilhamento, autenticação, capacidade, conclusão da sincronização, armazenamento offline e desconexão periódica na nuvem, no NAS e no HD externo.
6. Confirme se o tratamento de dados pessoais, informações do negócio e contratos, o período de retenção e o descarte seguro seguem as normas da organização.

## Procedimento do teste de restauração

1. Escolha arquivos importantes para o teste. Se possível, inclua arquivos alterados recentemente, formatos complexos, arquivos grandes e arquivos que exigem permissões.
2. Não toque nos originais antes do teste; use como destino de restauração outra pasta vazia, outro drive, outro PC ou outra conta. Nunca sobrescreva os originais.
3. Restaure os arquivos do backup e abra os arquivos restaurados. Confirme se edição, salvamento, abertura dos aplicativos necessários, links, anexos e permissões funcionam.
4. Compare o conteúdo, a data de atualização, o tamanho, anexos, imagens, tabelas, comentários e se as versões necessárias não estão faltando nos arquivos escolhidos. Se possível, use checksums ou ferramentas de comparação. Relate apenas o que foi efetivamente comparado.
5. Registre para que ponto os dados foram restaurados. Se não for a versão mais recente, verifique o intervalo de alterações que será perdido.
6. Registre os itens que falharam, os erros, as possíveis causas, as contramedidas e a data do próximo teste. Se não foi possível confirmar, não marque como aprovado.
7. Não misture os dados restaurados e os dados de teste criados no exercício com os originais, e descarte-os com segurança pelo método da organização.

## Condições a evitar

- Existe backup, mas ninguém nunca o abriu nem conferiu o conteúdo.
- O backup e os originais estão no mesmo disco, na mesma conta e dentro do mesmo alcance de um ransomware.
- Só é possível restaurar a versão mais recente; não há gerações antigas para exclusão acidental ou arquivos corrompidos.
- A senha mestra do gerenciador de senhas, a autenticação e as informações de recuperação ficaram fora do escopo do backup.
- Confundir a "lixeira" da nuvem e a exclusão por sincronização com backup imutável, outro serviço ou cópia off-site.
- Sobrescrever o ambiente real durante o teste ou misturar dados de teste no ambiente real.
- O procedimento de restauração existe apenas na memória de uma pessoa específica.

## Resumo

Mais importante do que a existência do backup é conseguir restaurar os dados necessários para o ponto e o local definidos, pelo procedimento verificado. Registre os resultados do teste e o que precisa ser corrigido na próxima vez, e repita periodicamente.

## Referências

- IPA (Information-technology Promotion Agency, Japão), "Contramedidas de segurança da informação no dia a dia" — backup regular e regra 3-2-1: [página](https://www.ipa.go.jp/security/anshin/measures/everyday.html) (verificado em: 2026-12-12)
- JPCERT Coordination Center, "FAQ para quem sofreu um ataque de ransomware invasor" — recuperação dos danos: [página](https://www.jpcert.or.jp/magazine/security/ransom-faq.html) (verificado em: 2026-12-12)
