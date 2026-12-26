---
layout: post
title: "Organizar os dados passados à geração de imagens por IA — material, formato, direitos e registros nessa ordem"
description: "Antes de passar imagens de referência e material à geração de imagens por IA, organiza a definição de uso e formato de saída, a divisão dos papéis do material, a uniformização de formato e tamanho, a conferência de direitos e dados pessoais e como guardar o registro das gerações."
category: ai
translation_key: ai-image-data-prep
lang: pt-BR
permalink: /pt-br/2026/12/15/ai-image-data-prep/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52187.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20image%20data%20prep&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

A geração de imagens por IA não recebe apenas um prompt. Situações como editar fotos existentes ou combinar imagens de referência de pessoas e produtos, usando material que você tem em mãos, aumentaram. Se nomes e formatos do material estiverem bagunçados, não se sabe qual imagem tem qual papel e as refazimentos aumentam. Aqui reunimos o procedimento de organizar os dados antes de passar, divididos em quatro grupos: "uso e saída, papel do material, formato e tamanho, direitos e registro".

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="A organização dos dados passados à geração de imagens avança na ordem: uso e saída, papel do material, formato e tamanho, direitos e registro">
<defs><marker id="arraidataprep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Uso e saída</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Papel do material</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Formato e tamanho</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Direitos e registro</text>
</svg>
<figcaption>Defina o uso, escolha o material, organize o formato e leve a conferência de direitos e o registro como um par.</figcaption>
</figure>

## Decida primeiro o uso e o formato de saída

No início, decida para que a imagem será usada. Capa de blog, ilustração de material, post em redes sociais e recorte de produto exigem proporções e resoluções diferentes. No guia de geração de imagens da OpenAI constam tamanhos de saída como 1024x1024 (quadrado), 1536x1024 (horizontal) e 1024x1536 (vertical); tamanhos personalizados são múltiplos de 16 em largura e altura, e a proporção vai de 1:3 a 3:1. No guia do Imagen do Google Cloud também estão organizadas as proporções 1:1, 4:3, 3:4, 16:9 e 9:16. Se precisar de transparência, escolha PNG ou WebP. O critério de quando usar IA na imagem está organizado em ["Como dividir o uso da geração de imagens por IA"](/sns-affiliate-loop/pt-br/2026/12/15/ai-image-when-to-use/).

## Divida o material por papel

As imagens de referência não são passadas juntas: defina o papel uma a uma. O guia de prompts da OpenAI recomenda identificar cada imagem de entrada por número e objetivo (sujeito, estilo, roupa, fundo etc.) e explicar como combinar e qual elemento vai para onde. Divida as pastas em "sujeito", "estilo", "fundo" e "texto", e inclua o papel também no nome do arquivo. Para não misturar duplicados e versões antigas, limite a 1 ou 2 imagens recentes por papel.

| Material | Exemplo de papel | Conferência antes de passar |
| --- | --- | --- |
| Foto de pessoa | Sujeito, roupa | Consentimento da pessoa, quem aparece no fundo |
| Foto de produto | Forma, textura | Se o número do modelo é recente, fundo |
| Logo e texto | Atmosfera, restrições | Direito de uso, se pode sobrepor após a geração |
| Imagem de referência | Estilo, cores | Origem, permissão de uso comercial |

## Uniformize formato e tamanho dos arquivos

Antes de passar à IA, confirme formato, número de pixels, proporção e tamanho do arquivo. No guia de geração de imagens da OpenAI, a entrada de edição é imagem raster em PNG, JPEG, WebP etc., e mesmo quando a saída é SVG a entrada pressupõe raster. Se usar marcação (imagem transparente para indicar círculos), crie um PNG transparente com a mesma largura e altura da imagem original. Imagem original e anotação vão até 16.777.216 pixels cada, e o arquivo de anotação até 50 MB. O formato e tamanho da máscara diferem por modelo e endpoint, por isso confira as especificações do serviço. Se precisar de transparência, prepare um PNG com o fundo recortado e confira a olho se não ficou opaco depois da saída. Nomear como "data_uso_papel_sequencia" facilita registro e conferência. Dicas de composição veja também em ["Como indicar a composição na geração de imagens por IA"](/sns-affiliate-loop/pt-br/2026/12/15/iteration-180-ai-image-composition/).

## Confira direitos e dados pessoais

O material envolve consentimento de quem aparece e licença de uso da imagem. Fotos com pessoas: use apenas as com consentimento; imagens colhidas de redes sociais e resultados de busca não devem ser usadas, em princípio. O mesmo vale para fotos de clientes, materiais confidenciais, obras e logos de terceiros: confira as regras internas e os termos do serviço. O tratamento de dados pessoais pode ser conferido na «Lei de Proteção de Dados Pessoais etc.» da agência de proteção de dados do Japão. Como as fotos guardam informações de local e horário da captura, remova o desnecessário da cópia para envio e guarde o arquivo original à parte. Ao usar nuvem, confira se a configuração evita uso para treinamento e o período de armazenamento. O procedimento de anonimização está reunido em "Checklist para anonimizar dados antes de passar à IA".

## Guarde o registro das gerações

Para reduzir refazimentos, registre o que foi passado e o que saiu. Antes de comparar, salve prompts representativos, imagens de referência e saídas como base; assim fica fácil comparar diferenças depois. Ao comparar, iguale prompt, referência, tamanho, qualidade e formato de saída, mudando uma condição por vez. Na tabela, registre data, uso, nome do modelo, prompt, nome e origem das imagens de referência, proporção, nome do arquivo de saída e motivo da adoção. Para reproduzir a mesma saída, confira na documentação oficial se configurações de aleatoriedade como seed estão disponíveis (o suporte varia por serviço).

## Resumo

- Decida primeiro uso e formato de saída (proporção, tamanho, transparência)
- Divida as referências por papel e limite às 1 ou 2 mais recentes
- Confira limites de formato, pixels e tamanho e preserve os arquivos originais
- Deixe em par a conferência de pessoas, direitos e dados pessoais e o registro das gerações

## Referências

- OpenAI, «Image prompting»: [Página](https://developers.openai.com/api/docs/guides/image-prompting) (verificado em: 2026-12-15)
- OpenAI, «Image generation»: [Página](https://developers.openai.com/api/docs/guides/image-generation) (verificado em: 2026-12-15)
- Google Cloud, «Imagen prompt guide»: [Página](https://cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide) (verificado em: 2026-12-15)
- Agência de Proteção de Dados Pessoais do Japão, «Lei de Proteção de Dados Pessoais etc.»: [Página](https://www.ppc.go.jp/personalinfo/) (verificado em: 2026-12-15)
