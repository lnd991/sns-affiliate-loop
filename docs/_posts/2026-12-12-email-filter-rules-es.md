---
layout: post
title: "Configuración de filtrado de correo electrónico de trabajo ― Desde el diseño de carpetas hasta el orden de las reglas"
description: "Para organizar los correos electrónicos de trabajo en carpetas o etiquetas, organizamos los pasos para decidir primero el diseño de la clasificación, crear reglas basadas en el dominio del remitente y el asunto, y probar el orden y el alcance de aplicación. También se organiza la distinción entre los correos que se pueden automatizar y los que deben revisar las personas."
category: business
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-844.svg
translation_key: email-filter-rules
lang: es
permalink: /es/2026/12/12/email-filter-rules/
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%93%E3%82%B8%E3%83%8D%E3%82%B9%E3%83%A1%E3%83%BC%E3%83%AB&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Cuando las consultas, las facturas, las entregas y las notificaciones se mezclan en la misma bandeja de entrada, los correos importantes se pierden. Organiza los pasos para decidir primero la clasificación, crear reglas limitadas y probarlas.

## Decidir primero el diseño de las carpetas

En Gmail se usan «etiquetas» y en Outlook se usan «carpetas». Las etiquetas de Gmail son diferentes de las carpetas (página de ayuda de Gmail). Decide primero cuatro sistemas grandes.

- Clientes: por nombre de empresa
- Casos: trabajos en curso
- Administración: facturas, contratos, impuestos, banco
- Recibos y notificaciones: cosas que solo se leen

Nombra los casos como «2026_12_Cliente_Producción», incluyendo el año, el mes y el nombre de la contraparte, y mantén el formato uniforme. No los divides en demasiados detalles al principio; mantén entre 10 y 15 carpetas.

## Crear condiciones basadas en el dominio del remitente y el asunto

La combinación de «de quién» y «palabras del asunto» es fácil de manejar. Si el dominio del cliente es example.co.jp, combina from:(@example.co.jp) con subject:(factura OR presupuesto). Como las expresiones japonesas de los asuntos varían (factura, solicitud de pago, cotización, entrega, etc.), combina las expresiones que se te ocurran con OR.

En Gmail, prueba las condiciones en el cuadro de búsqueda, mira los resultados y luego crea el filtro. Se pueden usar operadores de búsqueda como from:, subject:, has:attachment, filename:pdf. En Outlook, ve a «Configuración» → «Correo» → «Reglas» y crea una nueva regla con «Remitente» o «Asunto» como condición y «Mover a carpeta» como acción.

## Evitar el filtrado excesivo

Si filtras solo por el remitente, los boletines informativos, las notificaciones automáticas, las facturas y las respuestas de la misma empresa terminarán todos en el mismo lugar. Limita los objetos a mover y deja en la bandeja de entrada lo siguiente:

- Correos de casos en curso que necesitan respuesta o juicio
- Contratos, cambios de monto, fecha de entrega
- Contacto de un nuevo cliente
- Notificaciones de pagos, bancos, impuestos, procedimientos legales
- Contactos que contienen información personal o archivos adjuntos

No uses reglas para el juicio de correo no deseado o eliminación; déjalo a las funciones del servicio y al bloqueo de remitentes. No uses reglas de reenvío a menos que tengan un propósito claro, ya que pueden provocar filtración de información o envíos erróneos. La ayuda de Gmail indica que las reglas de reenvío se aplican solo a los nuevos correos. Si es necesario, confirma el destino y los permisos, y envíalos de forma segura. Para confirmar antes de enviar, consulta también la lista de comprobación para prevenir envíos erróneos de correo electrónico.

## Usar diferenciadamente mensajes leídos y no leídos, y archivo

No todas las acciones de clasificación son «mover».

- Recibos y notificaciones: mueve a etiqueta o carpeta y marca como leído
- Facturas y respuestas pendientes: deja sin leer para poder procesarlas después
- Boletines informativos de solo lectura: mueve del bandeja de entrada a archivo y consúltalos con la etiqueta cuando sea necesario

En el filtro de Gmail también se pueden seleccionar acciones como marcar como leído o archivar. En Outlook se pueden combinar «Mover a carpeta» y «Marcar como leído». Deja los correos que no quieres pasar por alto como no leídos.

## Confirmar el orden y las pruebas

Las reglas de Outlook se aplican en orden de la lista, y si la opción «Detener procesamiento de más reglas» está activada, solo se ejecuta la primera regla que coincida (ayuda de Microsoft). Coloca las condiciones específicas arriba y las condiciones amplias abajo.

Después de configurar, confirma en el siguiente orden.

1. Envía un correo de prueba a ti mismo con asunto y remitente diferentes
2. Antes de aplicar a correos existentes, comprueba en los resultados de búsqueda que el objetivo no sea demasiado amplio
3. Durante una semana, comprueba diariamente el destino y el estado de no leído, y si se mueve por error, reduce las condiciones o detén la regla

## Filtrar archivos desde el buscar

A veces buscar es más rápido que «dónde se guardó».

- from:cliente.co.jp subject:factura
- has:attachment filename:pdf newer_than:30d
- label:notasdecredito after:2026/01/01

Al buscar en japonés, ten cuidado con las variaciones de escritura (con o sin 株式会社, ancho completo y medio). Prueba con la expresión real que llegó. Guarda las búsquedas frecuentes en notas. Una vez al mes, revisa el número de elementos de cada carpeta y las reglas que se mueven demasiado. Guarda solo las carpetas de recibos y facturas para los períodos de declaración fiscal y contabilización, y vuelve a los originales después.

## Resumen

- Decide primero la clasificación de 4 sistemas y unifica los nombres
- Combina el dominio del remitente y el asunto con OR
- Mantén los correos importantes como no leídos solo moviéndolos
- Crea reglas desde condiciones estrechas y pruébalas durante una semana

Lectura recomendada: Organización de carpetas y búsqueda de correo electrónico — Cómo usar etiquetas y condiciones de búsqueda

## Referencias

- Ayuda de Gmail «Crear reglas de filtro de correo»: [página](https://support.google.com/mail/answer/6579?hl=ja) (verificado: 2026-12-12)
- Ayuda de Gmail «Crear y administrar etiquetas en Gmail»: [página](https://support.google.com/mail/answer/118708?hl=ja) (verificado: 2026-12-12)
- Ayuda de Gmail «Refinar las búsquedas en Gmail»: [página](https://support.google.com/mail/answer/7190?hl=ja) (verificado: 2026-12-12)
- Soporte de Microsoft «Administrar mensajes de correo electrónico con reglas en Outlook»: [página](https://support.microsoft.com/en-us/office/manage-email-messages-by-using-rules-c24f5dea-9465-4df4-ad17-a50704d66c59) (verificado: 2026-12-12)
