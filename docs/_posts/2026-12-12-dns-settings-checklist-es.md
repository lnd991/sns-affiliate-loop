---
layout: post
title: "Cómo comprobar la configuración DNS cuando un sitio no se abre o va lento"
description: "Cuando solo un sitio no se abre, al cambiar el Wi-Fi no conecta, o solo la primera visualización es lenta, sospecha del DNS y comprueba: el registro de los valores actuales, la comparación con nslookup, el borrado de la caché, y los pasos para el cambio temporal del DNS y volver a lo anterior."
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-926.svg
translation_key: dns-settings-checklist
lang: es
permalink: /es/2026/12/12/dns-settings-checklist/
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B0CDWRJ32Q/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Cuando un sitio web no se abre o va lento, cambiar de repente el DNS no es la mejor estrategia. El DNS es el mecanismo que convierte los nombres de dominio en direcciones IP. Separa primero si la causa es el DNS, la línea o el lado del sitio.

## Indicaciones de los síntomas que hacen sospechar del DNS

- Si solo un sitio no se abre: es posible un fallo de ese sitio o la caché. Si los demás abren, sospecha del lado del sitio.
- Si no se abre ninguno: alguno entre el DNS del terminal, el router o la línea.
- Si es solo justo después de cambiar el Wi-Fi: la configuración DNS de cada destino de conexión o el efecto de la VPN.
- Si solo la primera visualización es lenta: es posible la resolución de nombres o la caché.
- Si el contenido es pesado: sospecha también de la línea o el servidor. Para el método de medición, véase la lista de comprobación previa para la medición de velocidad de la red doméstica.

## Confirma la configuración DNS actual

En Windows, ejecuta `ipconfig /all` en el símbolo del sistema y mira «Servidores DNS». También se puede confirmar en la aplicación de configuración en «Red e Internet» > adaptador > «Asignación de servidores DNS», y en PowerShell se puede listar con `Get-DnsClientServerAddress`.

En macOS: «Ajustes del sistema» > «Red» > servicio > «Detalles» > «DNS».

Anota los valores junto con una captura de pantalla. Si quedan configuración manual, VPN o el «DNS seguro» del navegador, pueden sobrescribirse.

## ¿Cuál tiene prioridad: el router o el sistema operativo?

El DNS especificado manualmente en el terminal tiene normalmente prioridad sobre el que reparte el router. La configuración del router afecta a todos los terminales, y la VPN o el DoH (DNS over HTTPS) del navegador pueden sobrescribir aún más. Cámbialos de uno en uno y registra. Para el lado del router, consulta también la lista de comprobación previa para cambiar la configuración DNS del router.

## Comparar con nslookup

Consulta al DNS actual con `nslookup example.com`, y compara con otro DNS usando `nslookup example.com 8.8.8.8`.

- Si ambos dan el mismo resultado: no necesariamente la causa es el DNS.
- Si falla solo el actual: un problema del DNS actual o de la ruta.
- Si fallan ambos: posible causa en el dominio o en la línea.
- Si tarda cada vez: la resolución de nombres es lenta.

Guarda el texto del error (timed out, Nonexistent domain, etc.).

## Cambiar temporalmente a un DNS público

Hay un método de probar 8.8.8.8 o 1.1.1.1 para identificar. Registra los valores originales y prueba solo en un equipo. Si abre, la causa es muy probablemente el DNS, pero antes de seguir usándolo, comprueba la política de privacidad del proveedor y el efecto en los sistemas internos, el correo y la VPN, y restaura cuando hayas acabado.

## Borrar la caché DNS

En Windows se borra con `ipconfig /flushdns` y se puede confirmar con `ipconfig /displaydns`. En macOS, tras cambiar la configuración, reconecta la red o reinicia para confirmar.

## Qué confirmar antes de cambiar

- Qué quieres arreglar
- Los valores previos al cambio y cómo restaurarlos
- El rango de terminales afectados
- La configuración recomendada del proveedor
- El efecto en los sistemas internos, el correo y la VPN

Si cambias «porque parece que irá más rápido» sin objetivo, ya no podrás seguir la causa.

## Precauciones de seguridad

El DoH cifra las consultas con HTTPS y previene la interceptación. Sin embargo, si se usa el DoH propio del navegador, parece que la configuración DNS del sistema operativo no está en vigor. Como en el DNS público se transmite el nombre consultado, lee la explicación del proveedor sobre el tratamiento de los registros. También es importante no instalar fácilmente herramientas de «aceleración DNS».

## Puede ser un fallo del lado del sitio o del proveedor

Si es un solo sitio, mira la información de fallo de ese sitio, y prueba con otra línea como el uso compartido de conexión. Si no se abre ninguno, mira la información de fallo del proveedor, y reinicia el router solo una vez. En lugar de repetir la inicialización, anota los resultados de identificación y consulta.

## Resumen

- Identifica si es el DNS a partir de los síntomas
- Registra los valores actuales antes de cambiar
- Compara con otro DNS usando nslookup
- Restaura los cambios temporales
- Ten cuidado con la sobrescritura por DoH o VPN

## Referencias

- JPNIC, «¿Qué es el DNS?»: [página](https://www.nic.ad.jp/ja/basics/beginners/dns.html) (verificado: 2026-12-12)
- Apple, «Cambiar la configuración de DNS del Mac»: [página](https://support.apple.com/ja-jp/guide/mac-help/mh14127/mac) (verificado: 2026-12-12)
- Microsoft, «ipconfig»: [página](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/ipconfig) (verificado: 2026-12-12)
- Microsoft, «nslookup»: [página](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/nslookup) (verificado: 2026-12-12)
- Microsoft, «Get-DnsClientServerAddress»: [página](https://learn.microsoft.com/ja-jp/powershell/module/dnsclient/get-dnsclientserveraddress) (verificado: 2026-12-12)
- Microsoft, «Proteger el cliente DNS mediante HTTPS (DoH) en Windows Server 2022»: [página](https://learn.microsoft.com/ja-jp/windows-server/networking/dns/doh-client-support) (verificado: 2026-12-12)
