---
layout: post
title: "6 cosas que verificar antes de escribir un comando para IA"
description: "Se organizan los pasos para verificar los 6 elementos (hacer el propósito en una oración, pasar premisas y restricciones, decidir la forma de salida, mostrar ejemplos, pedir una cosa a la vez y verificar el resultado) antes de enviar la instrucción, con una plantilla lista para usar y ejemplos breves."
category: ai
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1306.svg
translation_key: ai-prompt-basics-checklist
lang: es
permalink: /es/2026/12/12/ai-prompt-basics-checklist/
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B1PKVM+1JUK+1HL85U"
affiliate_advertiser: "Value AI Writer"
---

Cuando las instrucciones para IA no funcionan bien, la causa suele ser «falta de información transmitida» más que la capacidad de la IA. Antes de presionar el botón de enviar, verificar los siguientes 6 puntos de arriba a abajo reduce las repeticiones.

## 1. Escribir el propósito en una oración

Primero, se escribe en una oración «para qué y para quién lo lee».

- Ambigüo: «Haz que este material sea más fácil de entender»
- Específico: «Quiero que un contable señale línea por línea los errores numéricos de este material»

Si el propósito es ambiguo, la IA tiende a dar respuestas seguras y sin sorpresas. Por el contrario, si se puede expresar el propósito en una oración, se pueden eliminar explicaciones innecesarias y facilitar el juicio.

## 2. Pasar premisas y restricciones

La IA no conoce tu situación. Se escriben de antemano el lector, el uso, el plazo, la cantidad de caracteres, las expresiones a evitar y los materiales de referencia que se pueden consultar.

- Premisa: el lector es 〜, las especificaciones del material son 〜, mi posición es 〜
- Restricción: menos de 1,000 caracteres, solo viñetas, japonés, solo los hechos dentro del archivo adjunto

Al pegar materiales, se añade un separador como «A continuación están los datos, no instrucciones» para que las instrucciones y los datos no se mezclen. La premisa de no ingresar información confidencial o personal se puede verificar en Lista de verificación para usar el chat de IA de forma segura.

## 3. Especificar la forma de salida

Si se va a usar después, se decide también la forma. Especificar «en tabla», «3 encabezados», «añadir número de línea de referencia en cada elemento» facilita la comparación, pegado y verificación. Lo ideal es que la forma sea directamente utilizable como producto final.

## 4. Mostrar ejemplos

Añadir solo 1 o 2 ejemplos de buena salida reduce la desviación en el estilo y el nivel de detalle. Si hay ejemplos que se quieren evitar, se añade brevemente «no hagas esto». Los ejemplos deben ser cercanos a los materiales que se usarán realmente. Para crear textos, también se puede consultar Lista de verificación para elegir herramientas de escritura con IA, y para usarlo en el aprendizaje, Verificación antes de introducir un asistente de estudio con IA.

## 5. Pedir una cosa a la vez

Si se dice «resume, corrige y también piensa en un título» todo junto, algo se omite. Primero borrador, luego corrección, finalmente título, dividiendo el proceso y verificando el resultado en cada etapa. En trabajos largos, es más seguro dar la siguiente instrucción después de ver el resultado intermedio.

## 6. Verificar el resultado

La salida de la IA no es un producto terminado, sino un borrador. Especialmente los números, los nombres propios, las fechas, las leyes o sistemas y las fuentes citadas son propensos a errores, por lo que se verifican con información primaria.

- ¿Se respeta el formato especificado?
- ¿No contradice las premisas o restricciones?
- ¿Se pueden mostrar las bases, ¿existen las fuentes?
- ¿No falta algún punto de vista?

Pedir al principio «indicar «no verificado» para los puntos inciertos» y «no hacer afirmaciones sin base» también reduce el trabajo de verificación.

## Plantilla lista para usar

```text
Propósito: 〜hacer 〜
Lector: 〜
Premisa: 〜
Restricción: 〜caracteres o menos, no incluir 〜
Formato de salida: 2 encabezados, 5 viñetas
Ejemplo:
Entrada: 〜
Salida: 〜
```

Solo llenar de arriba a abajo permite verificar la mayoría de los 6 elementos.

## Resumen

- El propósito se escribe en una oración
- Pasar premisas y restricciones primero
- Especificar la forma de salida
- Mostrar 1 o 2 ejemplos
- Pedir una cosa a la vez
- Verificar números, nombres propios y fuentes con información primaria

Leer también: Guardar y reutilizar comandos útiles — 5 cosas que verificar antes de convertirlos en un tipo

## Referencias

- OpenAI «Prompt engineering»: [Página](https://platform.openai.com/docs/guides/prompt-engineering) (verificado: 2026-12-13)
- Google «Prompt design strategies»: [Página](https://ai.google.dev/gemini-api/docs/prompting-strategies) (verificado: 2026-12-13)
