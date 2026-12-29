---
layout: post
title: "Lista de verificación antes de usar traducción con IA"
description: "Antes de pasar el texto original a la traducción con IA, se organizan los pasos para verificar la forma de pasar el texto original, la especificación de términos y estilo, la verificación de nombres propios y números, la traducción inversa, las expresiones culturales y la verificación final por una persona."
category: ai
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1307.svg
translation_key: ai-translation-review-checklist
lang: es
permalink: /es/2026/12/12/ai-translation-review-checklist/
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B1PKVM+1JUK+1HL85U"
affiliate_advertiser: "Value AI Writer"
---

La traducción con IA puede crear borradores de documentos y correos electrónicos en poco tiempo, pero quedan omisiones de significado, variaciones de términos y expresiones antinaturales. Para documentos enviados a clientes o textos publicados, decidir de antemano el orden de verificación antes de usarlo reduce los descuidos. La elección de herramientas también se puede consultar en Cómo elegir herramientas de escritura con IA, y el manejo de información confidencial en Lista de verificación para usar el chat de IA de forma segura.

## 1. Decidir el propósito y el lector

- ¿Es un borrador para uso interno, un documento para enviar al cliente o un artículo para publicar?
- ¿Es el lector una persona experta en ese campo o alguien que lo lee por primera vez?
- ¿Dónde están las partes donde no se permiten errores, como importes, fechas, condiciones contractuales o instrucciones de seguridad?

Primero se decide si es «para borrador» o «para producto terminado».

## 2. Pasar el texto original tal cual

- Pasar sin romper la estructura de encabezados, párrafos, tablas y listas.
- Añadir el contexto anterior y posterior y la explicación del significado de los términos.
- Separar claramente las instrucciones y el texto original, como «A continuación está el texto original».
- En documentos largos, dividir por secciones, pero añadir el mismo glosario cada vez.
- No corregir los errores tipográficos del texto original por cuenta propia. Si una modificación cambia el significado, confirmanlo con el creador.

La información confidencial y los datos personales no se pegan tal cual; se reemplazan o se usa una herramienta con contrato de que no se usa para el aprendizaje.

## 3. Especificar términos y estilo

- Decidir los términos a traducir y los que no se traducen (nombres de productos, códigos, URL).
- Unificar la misma traducción para el mismo término (por ejemplo, workspace es «ワークスペース»).
- Especificar el estilo (estilo です・ます / だ・である, nivel de honoríficos, primera persona).
- Especificar el formato de salida y la notación (mantener Markdown, 2026年12月13日, 1,000円).

La API de DeepL puede fijar expresiones con glosarios, reglas de estilo y memoria de traducción, y Google Cloud Translation también puede especificar traducciones de nombres de productos o palabras ambiguas con glosarios.

Ejemplo de solicitud:

> Traduzca el siguiente japonés al inglés. El lector es un socio comercial en el extranjero, con estilo de documento comercial cortés. «見積書» se unifica como quotation, «納品» como delivery, y no cambie los importes, fechas y números de modelo. No traduzca las URL y los nombres de productos, y añada «[要確認]» para los puntos desconocidos.

## 4. Verificar nombres propios y números

No solo leer la traducción, sino verificar uno por uno alineándola con el original.

| Elemento a verificar | Qué mirar |
| --- | --- |
| Nombres de personas, empresas, productos | ¿La notación no ha cambiado, ¿coincide con la notación oficial? |
| Números de modelo, códigos, URL | ¿No se han traducido ni faltan símbolos? |
| Importes, porcentajes | ¿No han cambiado las cifras, los puntos decimales, los símbolos de moneda, el ancho completo y medio? |
| Fechas, períodos | ¿No se ha desplazado el orden de año, mes y día, ¿el límite antes y después, ¿el día de la semana? |
| Negación, condiciones | ¿No se ha invertido «〜no hacer» / «〜en caso de»? |

Se busca el mismo valor en el original y la traducción para los números, y se verifica la notación de nombres de personas y productos en los sitios oficiales.

## 5. Verificar con traducción inversa

La traducción inversa es un método para volver a traducir el texto traducido al idioma original y ver si el significado coincide con el original.

- Hacerlo solo en párrafos importantes como contratos, importes y procedimientos.
- Verificar si el sujeto, la negación, las condiciones, el tiempo verbal y la cantidad no han cambiado.
- No es necesario que sea exactamente la misma frase que el original. Se busca la desviación de significado.
- No se usa para juzgar el estilo o la naturalidad.

Las partes desviadas se vuelven a traducir desde el original o se confirman con una persona.

## 6. Verificar expresiones culturales

- Los proverbios y modismos se explican en significado o se reemplazan por expresiones cercanas.
- Se verifica si los saludos estacionales, eventos y expresiones religiosas se adaptan a la cultura del lector.
- Los títulos de respeto y formas de llamar se adaptan a las costumbres locales, incluido el orden de los nombres.
- Los ejemplos, chistes y esloganes publicitarios no se traducen literalmente, sino que se prioriza la intención.
- Verificar si los colores, números y animales tienen otros significados.

Cuando se tenga dudas, se hace que la IA explique «¿cómo se transmitirá esta expresión a los lectores locales?» y una persona juzga.

## 7. Verificación final por una persona

- Una persona que pueda leer tanto el original como la traducción verifica errores de significado, omisiones y suplementos innecesarios.
- Verificar si los términos y el estilo están unificados, y si es una expresión sin problemas para publicar o enviar.
- Devolver los términos traducidos confirmados al glosario y registrar quién corrigió qué parte.

ISO 17100:2015 es un estándar que define los requisitos de calidad para servicios de traducción, y la salida bruta de traducción automática está excluida. La traducción de IA se trata como un borrador, y lo básico es usarla después de pasar por la verificación humana.

## Resumen

- Decidir el propósito y el lector, y usarlo con la premisa de que una persona haga la verificación final
- Pasar el texto original preservando la estructura y el contexto, y especificar términos, estilo y notación
- Verificar nombres propios y números alineándolos con el original
- Usar la traducción inversa para verificar desviaciones de significado, no para juzgar el estilo
- Verificar las expresiones culturales hasta cómo se transmitirán a los lectores locales

## Referencias

- ISO «ISO 17100:2015 Translation services — Requirements for translation services»: [Página](https://www.iso.org/standard/59149.html) (verificado: 2026-12-13)
- DeepL «API Documentation»: [Página](https://developers.deepl.com/docs) (verificado: 2026-12-13)
- Google Cloud «Creating and using glossaries (Advanced)»: [Página](https://cloud.google.com/translate/docs/advanced/glossary) (verificado: 2026-12-13)
