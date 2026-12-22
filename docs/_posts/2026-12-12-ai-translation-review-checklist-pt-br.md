---
layout: post
title: "Checklist antes de usar tradução por IA"
description: "Passos para, antes de passar o original à tradução por IA, executar em ordem a forma de passar o texto, a especificação de termos e estilo, a conferência de nomes próprios e números, a tradução reversa, as expressões culturais e a confirmação final por pessoas."
category: ai
translation_key: ai-translation-review-checklist
lang: pt-BR
permalink: /pt-br/2026/12/12/ai-translation-review-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1307.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20review&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

A tradução por IA cria rascunhos de documentos e e-mails em pouco tempo, mas deixa falhas de sentido, oscilações de termos e expressões não naturais. Em documentos para parceiros ou textos para publicar, definir a ordem de conferência antes de usar reduz omissões. Para a escolha da ferramenta, veja também o guia de escolha de ferramentas de escrita com IA; para o manuseio de informações sigilosas, veja também o checklist para usar chat de IA com segurança.

## 1. Defina o objetivo e o leitor

- Rascunho interno, documento para cliente ou artigo para publicar
- O leitor é especialista no tema ou está lendo pela primeira vez
- Onde o erro não é tolerável, como valores, datas, condições contratuais e instruções de segurança

Decida antes se é «para rascunho ou produto final».

## 2. Passe o original tal como está

- Passe sem quebrar a estrutura de títulos, parágrafos, tabelas e tópicos
- Acrescente o contexto e a explicação do sentido dos termos
- Separe claramente a instrução do original, como «o que segue é o original»
- Divida documentos longos por seção, mas anexe o mesmo glossário toda vez
- Não corrija por conta própria erros do original; mudanças de sentido são confirmadas com quem escreveu

Informações sigilosas e pessoais não são coladas tal como estão: substitua ou use ferramenta com contrato de não uso para treinamento.

## 3. Especifique termos e estilo

- Defina os termos que serão traduzidos e os que não serão (nomes de produto, código, URL)
- Unifique o mesmo termo na mesma tradução (exemplo: workspace fica «workspace»)
- Especifique o estilo (formal ou informal, nível de tratamento, pronome de primeira pessoa)
- Especifique a forma de saída e a notação (manter Markdown, 13 de dezembro de 2026, 1.000 ienes)

A API do DeepL fixa expressões com glossário, regras de estilo e memória de tradução, e o Google Cloud Translation também permite especificar traduções de nomes de produto e termos ambíguos por glossário.

Exemplo de instrução:

> Traduza o texto em japonês a seguir para o inglês. O leitor é um parceiro no exterior, em estilo de documento comercial cortês. Unifique «orçamento» como quotation e «entrega» como delivery e não altere valores, datas e códigos de modelo. Não traduza URLs e nomes de produto e marque os pontos desconhecidos como «[a confirmar]».

## 4. Confira nomes próprios e números

Não leia só a tradução: confira item por item com o original ao lado.

| Item a conferir | Onde olhar |
| --- | --- |
| Nomes de pessoas, empresas e produtos | Se a grafia não mudou e coincide com a oficial |
| Códigos de modelo, código e URL | Se não foram traduzidos ou perderam símbolos |
| Valores e porcentagens | Se dígitos, ponto decimal, símbolo de moeda e largura de caracteres não mudaram |
| Datas e períodos | Se a ordem ano-mês-dia, os limites de prazo e os dias da semana não deslocaram |
| Negação e condição | Se «não fazer» e «no caso de» não inverteram |

Procure nos dois textos os mesmos valores e confirme nomes e produtos nos sites oficiais.

## 5. Confirme com tradução reversa

A tradução reversa é o método de voltar a tradução para o idioma original e ver se o sentido combina com o original.

- Faça só nos parágrafos importantes, como contratos, valores e procedimentos
- Veja se sujeito, negação, condição, tempo e quantidade não mudaram
- Não precisa virar exatamente a mesma frase; procure desvios de sentido
- Não use para julgar estilo ou naturalidade

Nos pontos desviados, volte ao original e retraduza ou confirme com uma pessoa.

## 6. Veja as expressões culturais

- Provérbios e expressões idiomáticas: explique o sentido ou troque por expressão próxima
- Saudações de estação, eventos e expressões religiosas: confirme se combinam com a cultura do leitor
- Tratamentos e formas de chamar: ajuste aos costumes locais, incluindo a ordem dos nomes
- Metáforas, piadas e textos publicitários: sem traduzir ao pé da letra, priorize a intenção
- Confirme se as associações de cores, números e animais não viram outro sentido

Em caso de dúvida, peça à IA que explique «como essa expressão chega ao leitor local» e decida como pessoa.

## 7. Uma pessoa faz a confirmação final

- Alguém que leia original e tradução confere erros de sentido, omissões e complementos desnecessários
- Veja se termos e estilo estão unificados e se a expressão pode ser publicada ou enviada
- Devolva os termos definidos ao glossário e registre quem corrigiu o quê

A ISO 17100:2015 é a norma de requisitos de qualidade de serviços de tradução e a saída pura de tradução automática fica fora do escopo. Trate a tradução da IA como rascunho e use só após confirmação humana.

## Resumo

- Defina objetivo e leitor e use com a premissa de confirmação final humana
- Passe o original mantendo estrutura e contexto e especifique termos, estilo e notação
- Confira nomes próprios e números com o original ao lado
- Use a tradução reversa para conferir desvios de sentido, não para julgar estilo
- Nas expressões culturais, veja até como chegam ao leitor local

## Referências

- ISO, «ISO 17100:2015 Translation services — Requirements for translation services»: [Página](https://www.iso.org/standard/59149.html) (verificado em: 2026-12-13)
- DeepL, «API Documentation»: [Página](https://developers.deepl.com/docs) (verificado em: 2026-12-13)
- Google Cloud, «Creating and using glossaries (Advanced)»: [Página](https://cloud.google.com/translate/docs/advanced/glossary) (verificado em: 2026-12-13)
