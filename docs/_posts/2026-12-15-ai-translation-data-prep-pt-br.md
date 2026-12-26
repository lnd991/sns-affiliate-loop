---
layout: post
title: "Organizar os dados passados à tradução por IA — procedimento para arrumar original, termos e símbolos"
description: "Antes de passar o original à tradução por IA, reúne o procedimento de organização: decidir o objetivo, remover elementos desnecessários, dividir as frases em partes curtas e respeitar glossários e símbolos de inserção."
category: ai
translation_key: ai-translation-data-prep
lang: pt-BR
permalink: /pt-br/2026/12/15/ai-translation-data-prep/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52189.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20data%20prep&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Quando o resultado da tradução por IA fica estranho, a causa frequentemente não está só na tradução, mas no original passado. Só arrumar o original em textos curtos, definir os termos e respeitar a posição dos símbolos já facilita conferir a tradução. Reunimos o procedimento de organização antes de passar à tradução por IA.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Os dados passados à tradução por IA se arrumam na ordem: objetivo, original, termos e símbolos">
<defs><marker id="arrow-ai-translation-data-prep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Objetivo</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Original</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Termos</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Símbolos</text>
</svg>
<figcaption>Não passe o original como veio: arrume na ordem objetivo, original, termos e símbolos.</figcaption>
</figure>

## Decida antes o objetivo e o leitor

Escreva em uma frase "para que traduzir". Para apenas ler um material, o sentido geral basta; e-mail para cliente ou aviso público exige exatidão pronta para uso. Interno e para cliente diferem em como complementar a explicação. Estilo de escrita, forma de datas e moedas e nomes de produtos em dúvida de traduzir: decidir nesta etapa reduz correções. A escolha de ferramentas por uso está organizada em ["Como dividir o uso da tradução por IA"](/sns-affiliate-loop/pt-br/2026/12/15/ai-translation-when-to-use/).

## Retire do original o que não precisa traduzir

Originais copiados de PDF e páginas web trazem elementos sem necessidade de tradução: números de página, cabeçalhos, sumário, anúncios, restos de notas de rodapé e erros de OCR. Se deixados, fragmentos curtos são traduzidos em massa e o encadeamento do texto fica confuso. Extraia só o corpo, una quebras de linha no meio de parágrafos e separe parágrafos amontoados em uma linha. Confira tabela por célula e marque células mescladas e vazias. Legendas de figuras e títulos de tabelas trate separados do corpo.

## Frase curta, um tópico por parágrafo

Quanto mais longa a frase, mais sujeitos omitidos e mais dêiticos, mais fácil a tradução por IA errar a leitura. Se uma frase traz dois ou mais assuntos, separe nos cortes de sentido. Condições como "não fazer" e correspondências como "se A, então B" precisam continuar conectadas mesmo após separar. Troque "isso", "aquilo" e "a mesma empresa" por nomes concretos. Um parágrafo, um tópico; procedimentos em listas. Títulos separados do corpo, como frases curtas independentes, preservam a estrutura também na tradução.

## Monte antes o glossário e as regras de escrita

Nomes próprios e termos de negócio se definem antes de traduzir. O glossário do Cloud Translation é um dicionário para traduzir com consistência termos específicos de área, voltado a uma palavra ou expressões curtas de até 5 palavras. Os arquivos aceitam TSV, CSV e TMX; em TSV/CSV sem linha de cabeçalho, os idiomas são indicados no registro. Por padrão, diferencia maiúsculas e minúsculas. O glossário do DeepL também registra pares de tradução em TSV/CSV, com limites de tamanho e de comprimento por item. A tradução de documentos do Azure Translator também aceita glossários em CSV, XLIFF e TSV. Inclua nomes de produtos, empresas, cargos e siglas não traduzidas, e reúna em tabela à parte formas de tratamento, formato de datas e escrita de unidades.

## Não quebre símbolos de inserção e formatação

Formatação e símbolos são as partes que mais somem ou mudam de lugar na tradução. Tags de HTML, símbolos de Markdown, variáveis de inserção (como {name}), URLs, e-mails, código e nomes de arquivos não são alvo de tradução. Se presentes, substitua por tokens temporários únicos, traduza e restaure depois: é o caminho seguro. Tokens temporários devem ser cadeias que não aparecem no corpo, com a tabela de correspondência guardada. Nas tabelas, iguale a ordem das colunas e confira código de quebra de linha e codificação (UTF-8).

## Checklist antes de enviar

Antes de enviar, confira os itens de cima para baixo.

| Local de conferência | Quebras comuns | Medida antes de passar |
| --- | --- | --- |
| Nomes, contatos, clientes | Dados pessoais e confidenciais ficam no original | Substituir ou excluir e conferir o tratamento no serviço |
| Títulos e quebras | Parágrafo cortado no meio | Voltar a parágrafos inteiros e separar títulos |
| Termos | A mesma palavra com traduções diferentes | Incluir no glossário e definir o que traduzir |
| Símbolos e variáveis | Tags e { } desaparecem | Substituir por token único e restaurar após |
| Números, datas, unidades | Separadores e formatos mudam | Definir formato e conferir com o original depois |

A agência de proteção de dados do Japão emitiu alertas sobre serviços de IA generativa. Originais com nomes e contatos: confira o tratamento do serviço antes de enviar e, se necessário, exclua ou substitua. Confira também nome do arquivo, autor, histórico de alterações e linhas e colunas ocultas.

## Resumo

- Defina objetivo e leitor e delimite o que traduzir
- Retire elementos desnecessários, encurte as frases e um tópico por parágrafo
- Monte antes glossário e regras de escrita e proteja símbolos de inserção com tokens
- Confira dados pessoais antes de enviar e, após traduzir, compare lado a lado com o original

Para organização geral de dados antes da IA, veja "Organizar os dados passados ao chat de IA"; para conferir a tradução, ["Procedimento de conferência da tradução por IA"](/sns-affiliate-loop/pt-br/2026/12/15/ai-translation-review-check/).

## Referências

- Agência de Proteção de Dados Pessoais do Japão, «Alertas sobre o uso de serviços de IA generativa»: [Página](https://www.ppc.go.jp/news/careful_information/230602_AI_utilize_alert) (verificado em: 2026-12-15)
- Google Cloud, «Creating and using glossaries (Advanced)»: [Página](https://cloud.google.com/translate/docs/advanced/glossary) (verificado em: 2026-12-15)
- Microsoft Learn, «What is Azure Translator document translation?»: [Página](https://learn.microsoft.com/en-us/azure/ai-services/translator/document-translation/overview) (verificado em: 2026-12-15)
- DeepL, «Create a glossary»: [Página](https://developers.deepl.com/docs/api-reference/glossaries) (verificado em: 2026-12-15)
