---
layout: post
title: "Lista de verificación de restauración de copias de seguridad"
description: "Para proteger los datos de PC y la nube, se confirman el objetivo de la copia de seguridad, el destino de almacenamiento, la frecuencia, las generaciones, la prueba de restauración, las claves, los registros y la mejora ante fallos."
category: device
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-452.svg
translation_key: backup-restore-drill-checklist
lang: es
permalink: /es/2026/12/12/backup-restore-drill-checklist/
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B08N4TY6RV/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Que exista una configuración de copia de seguridad y poder volver a los datos necesarios son cosas distintas. En el entrenamiento de restauración, se devuelve los datos actuales a otro lugar sin destruirlos, se abre el archivo y se verifican el contenido y los permisos.

## Objetivo y meta

| Ítem | Qué verificar |
| --- | --- |
| Datos importantes | Ubicación de trabajo, facturación, contratos, cualificaciones, economía doméstica, fotos, materiales de clientes, proyectos en curso, información de recuperación de contraseñas |
| Datos excluidos | Explicar claramente qué no se respalda, qué se guarda en otro sistema y qué no se puede obtener |
| Período problemático si se pierde | Hasta qué punto se quiere volver. ¿Justo después del cambio, el día anterior, la semana anterior o la versión final? |
| Tiempo de inactividad permitido | Tiempo hasta recuperar los datos y reanudar el trabajo. Separar el valor numérico del rendimiento verificado y el requerimiento |
| Frecuencia de almacenamiento | Automático o manual, diario o semanal, al cambiar, antes de enviar, etc. Tanto la versión más antigua como las generaciones anteriores |
| Período de retención | ¿Cuántas generaciones, días o meses se conservan? Período hasta darse cuenta de una eliminación accidental o una copia de seguridad dañada |
| Destino de almacenamiento | PC interno, disco externo, NAS, nube, otro servicio. ¿No se pierde todo a la vez con una sola falla? |

La «regla 321» de datos importantes presentada por IPA confirma tener 3 copias de los datos, hacer copias de seguridad en 2 tipos de medios diferentes y guardar 1 de ellas fuera del sitio. Se interpreta como 1 dato operativo + 2 copias de seguridad. Se ajusta según los requisitos de la organización y el riesgo aceptable.

## Verificación del estado de la copia de seguridad

1. Confirmar la fecha y hora del último éxito, registros de fallos, carpetas objetivo, aplicaciones objetivo, configuración de exclusión, capacidad y estado de ejecución automática.
2. Distinguir si la copia de seguridad está «ejecutada» o «restaurable». No terminar solo con el éxito del registro.
3. Verificar que se puedan leer tanto la versión más reciente como una generación algo antigua. Verificar si se puede hacer frente a eliminaciones accidentales o corrupción de archivos.
4. Si está cifrado, confirmar el lugar de almacenamiento y el método de obtención de la clave de restauración, la contraseña y el código de recuperación. Evitar el estado donde la clave también esté solo en el mismo medio perdido.
5. Verificar la configuración de uso compartido, autenticación, capacidad, sincronización completa, almacenamiento fuera de línea y extracción periódica de la nube, NAS y el disco externo.
6. Verificar si el manejo de información personal, información comercial y contratos, período de retención y eliminación segura cumplen con las normas de la organización.

## Procedimiento de entrenamiento de restauración

1. Elegir un archivo importante para el entrenamiento. Si es posible, incluir un archivo modificado recientemente, un formato complejo, un archivo grande y un archivo que requiere permisos.
2. Sin mover el original antes del entrenamiento, hacer que el destino de restauración sea una carpeta vacía, otra unidad, otra PC o otra cuenta. No sobrescribir el original.
3. Devolver el archivo desde la copia de seguridad, abrir el archivo restaurado y verificar si se pueden editar, guardar, iniciar la aplicación necesaria, enlaces, archivos adjuntos y permisos.
4. Comparar el contenido, la fecha de actualización, el tamaño, los archivos adjuntos, las imágenes, las tablas, los comentarios y las versiones necesarias del archivo elegido para ver si falta algo. Si es posible, usar herramientas de suma de verificación o comparación. Informar solo del alcance comparado.
5. Registrar hasta qué punto se ha retrocedido. Si no es la versión más reciente, confirmar el alcance de los cambios que se perderán.
6. Registrar el objetivo que falló, el error, las causas posibles, la respuesta y la fecha del próximo entrenamiento. Si no se puede verificar, no marcar como APROBADO.
7. Eliminar de forma segura los datos restaurados y los datos de prueba creados en el entrenamiento, sin mezclarlos con el original, según el método de la organización.

## Condiciones para evitar fallos

- Hay una copia de seguridad, pero no se ha verificado ni se puede abrir ni su contenido.
- La copia de seguridad y el original están en el mismo disco, la misma cuenta o dentro del alcance de influencia del mismo ransomware.
- Solo se devuelve la versión más reciente y no hay generaciones antiguas para eliminaciones accidentales o archivos dañados.
- La contraseña maestra del gestor de contraseñas, la autenticación y la información de recuperación se han omitido del objetivo de copia de seguridad.
- Confundir la «papelera» de la nube o la eliminación sincronizada con la copia de seguridad inmutable, otro servicio y el almacenamiento fuera del sitio.
- En el entrenamiento, sobrescribir la producción o mezclar datos de prueba en la producción.
- El procedimiento de restauración solo existe en la memoria de una persona específica.

## Resumen

No es la existencia de la copia de seguridad, sino que los datos necesarios puedan devolverse, en el momento decidido, al lugar decidido, con el procedimiento verificado. Se registran los resultados del entrenamiento y lo que se corregirá a continuación, y se repite periódicamente.

## Referencias

- Agencia de Promoción de Tecnología de la Información «Medidas de seguridad de la información en la vida diaria» Copia de seguridad periódica y regla 321: [Página](https://www.ipa.go.jp/security/anshin/measures/everyday.html) (verificado: 2026-12-12)
- Centro de Coordinación de Emergencias Informáticas de Japón «Preguntas frecuentes sobre ataque de ransomware intrusivo» Recuperación de daños: [Página](https://www.jpcert.or.jp/magazine/security/ransom-faq.html) (verificado: 2026-12-12)
