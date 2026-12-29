---
layout: post
title: "Vérifier les paramètres DNS lorsqu'un site ne s'ouvre pas ou est lent"
description: "Lorsqu'un site spécifique ne s'ouvre pas, que le Wi-Fi ne se connecte pas après un changement, ou que seul l'affichage initial est lent, organisez la procédure pour confirmer : enregistrement de la valeur actuelle, comparaison avec nslookup, suppression du cache, changement DNS temporaire et retour à l'état initial."
category: network
lang: fr
permalink: /fr/2026/12/12/dns-settings-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-926.svg
translation_key: dns-settings-checklist
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B0CDWRJ32Q/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Lorsqu'un site Web ne s'ouvre pas ou est lent, changer les DNS immédiatement n'est pas la meilleure solution. Les DNS sont le mécanisme qui convertit les noms de domaine en adresses IP. Identifiez d'abord si la cause est les DNS, la ligne ou le côté du site.

## Symptômes suggérant un problème DNS

- Un seul site ne s'ouvre pas : possibilité de panne du site ou de cache. Si les autres s'ouvrent, soupçonnez le côté du site.
- Aucun ne s'ouvre : l'un des DNS du terminal, du routeur ou de la ligne.
- Immédiatement après avoir changé de Wi-Fi : influence des paramètres DNS par connexion ou du VPN.
- Seul l'affichage initial est lent : possibilité de résolution de noms ou de cache.
- Le contenu est lourd : soupçonnez également la ligne ou le serveur. Pour la méthode de mesure, consultez Vérification avant l'introduction de la mesure de vitesse du réseau domestique.

## Vérifier les paramètres DNS actuels

Sous Windows, exécutez `ipconfig /all` dans l'invite de commandes et regardez « Serveurs DNS ». Vous pouvez également vérifier dans Paramètres > « Réseau et Internet » > Adaptateur > « Attribution des serveurs DNS », ou avec le PowerShell `Get-DnsClientServerAddress`.

Sous macOS : « Réglages du système » > « Réseau » > Service > « Détails » > « DNS ».

Notez les valeurs avec une capture d'écran. Si le réglage manuel, le VPN ou le « DNS sécurisé » du navigateur reste, ils peuvent écraser les paramètres.

## Routeur ou OS, lequel est prioritaire ?

Le DNS spécifié manuellement sur le terminal est généralement prioritaire sur celui distribué par le routeur. Les paramètres du routeur affectent tous les terminaux, et le VPN ou le DoH (DNS over HTTPS) du navigateur peuvent également écraser davantage. Changez et enregistrez un par un. Pour le côté routeur, consultez également Vérification avant de modifier les paramètres DNS du routeur.

## Comparer avec nslookup

Avec `nslookup example.com`, interrogez le DNS actuel, et avec `nslookup example.com 8.8.8.8`, comparez avec un autre DNS.

- Les deux sont identiques : la cause n'est pas nécessairement les DNS.
- Échec seulement maintenant : problème du DNS actuel ou du chemin.
- Les deux échouent : possibilité du côté du domaine ou de la ligne.
- Lent à chaque fois : la résolution de noms est lente.

Notez les messages d'erreur (timed out, Nonexistent domain, etc.).

## Changer temporairement vers un DNS public

Une méthode pour l'identification consiste à essayer 8.8.8.8 ou 1.1.1.1. Enregistrez la valeur initiale et essayez sur un seul terminal. Si cela s'ouvre, la cause est probablement les DNS, mais avant de continuer à l'utiliser, vérifiez la politique de confidentialité du fournisseur et l'impact sur les systèmes internes, le courrier électronique et le VPN, et revenez à l'état initial une fois l'utilisation terminée.

## Supprimer le cache DNS

Sous Windows, supprimez avec `ipconfig /flushdns` et vérifiez avec `ipconfig /displaydns`. Sous macOS, après modification des paramètres, reconnectez le réseau ou redémarrez pour vérifier.

## À confirmer avant de changer

- Quoi voulez-vous réparer ?
- La valeur avant modification et la manière de revenir en arrière
- La portée des terminaux affectés
- Les réglages recommandés par le fournisseur d'accès
- L'impact sur les systèmes internes, le courrier électronique et le VPN

Si vous changez simplement parce que « cela semble plus rapide » sans objectif, vous ne pourrez plus suivre la cause.

## Note de sécurité

Le DoH crypte les demandes en HTTPS, empêchant l'interception. Cependant, si le DoH propre au navigateur est utilisé, les paramètres DNS de l'OS peuvent sembler ne pas être effectifs. Comme le nom demandé est transmis au DNS public, lisez l'explication du fournisseur concernant le traitement des journaux. Il est également important de ne pas installer d'outils « d'accélération DNS » à la légère.

## Ce pourrait être une panne du côté du site ou du fournisseur d'accès

Si un seul site ne s'ouvre pas, vérifiez les informations de panne de ce site et essayez avec une autre ligne comme le partage de connexion. Si aucun ne s'ouvre, vérifiez les informations de panne du fournisseur d'accès et redémarrez le routeur une seule fois. Plutôt que de répéter l'initialisation, notez le résultat de l'identification et contactez le support.

## Résumé

- Identifiez si c'est les DNS à partir des symptômes
- Enregistrez la valeur actuelle avant de changer
- Comparez avec un autre DNS via nslookup
- Revenez à l'état initial après un changement temporaire
- Attention à l'écrasement par le DoH ou le VPN

## Références

- JPNIC « Qu'est-ce que le DNS » : [Page](https://www.nic.ad.jp/ja/basics/beginners/dns.html) (vérifié le : 2026-12-12)
- Apple « Modifier les paramètres « DNS » sur Mac » : [Page](https://support.apple.com/ja-jp/guide/mac-help/mh14127/mac) (vérifié le : 2026-12-12)
- Microsoft « ipconfig » : [Page](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/ipconfig) (vérifié le : 2026-12-12)
- Microsoft « nslookup » : [Page](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/nslookup) (vérifié le : 2026-12-12)
- Microsoft « Get-DnsClientServerAddress » : [Page](https://learn.microsoft.com/ja-jp/powershell/module/dnsclient/get-dnsclientserveraddress) (vérifié le : 2026-12-12)
- Microsoft « Protéger le client DNS via HTTPS (DoH) sous Windows Server 2022 » : [Page](https://learn.microsoft.com/ja-jp/windows-server/networking/dns/doh-client-support) (vérifié le : 2026-12-12)
