---
layout: post
title: "Vérification avant de concevoir les adresses IP du réseau domestique"
description: "Avant de fixer les adresses IP sur le réseau domestique, organisez la procédure pour confirmer les équipements à fixer, la plage DHCP, l'évitement des doublons, la conservation des enregistrements, l'impact des changements et la méthode de retour."
category: network
lang: fr
permalink: /fr/2026/12/12/home-network-ip-planning-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-793.svg
translation_key: home-network-ip-planning-checklist
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

En télétravail, à mesure que le nombre de PC, NAS, imprimantes et appareils domotiques augmente, les adresses IP peuvent changer à chaque redémarrage, rendant les dossiers partagés et les imprimantes inaccessibles. Fixer les adresses apporte de la stabilité, mais commencer sans définir la plage et les enregistrements peut entraîner des doublons ou des problèmes de connexion ultérieurement. Avant de commencer, organisez les équipements avec Vérification avant l'introduction de la création d'un schéma du réseau domestique, vérifiez l'accès à l'écran de configuration du routeur avec Vérification avant l'introduction de la confirmation des paramètres initiaux de l'interface d'administration du routeur, et pour fixer un NAS, consultez Vérification avant l'introduction du choix d'un NAS.

Il existe deux grandes méthodes de fixation : configurer l'adresse IP directement sur l'équipement, ou attribuer la même adresse à l'adresse MAC via la réservation DHCP du routeur. Cette dernière centralise la configuration sur le routeur et est plus facile à modifier en cas de remplacement d'équipement, donc envisagez d'abord si la réservation suffit.

## Éléments à vérifier avant l'introduction

| Élément à vérifier | À vérifier |
| --- | --- |
| Équipements à fixer | Avez-vous listé tous les équipements dont le changement d'adresse poserait problème : NAS, imprimante, PC de travail, caméra de surveillance, etc. Avez-vous défini des priorités |
| Plage DHCP | Avez-vous confirmé la plage d'attribution automatique (début et fin) dans l'interface d'administration du routeur et réservé une plage en dehors pour les adresses fixes |
| Évitement des doublons | Avez-vous vérifié que l'adresse souhaitée n'est pas actuellement utilisée, via la liste des équipements connectés dans l'interface d'administration, `ping` ou `arp -a` |
| Conservation des enregistrements | Avez-vous rassemblé sur une seule feuille le nom de l'équipement, l'adresse MAC, l'adresse IP fixe ou automatique, la date de configuration, et sauvegardé |
| Impact des changements | Avez-vous listé les équipements dont la déconnexion serait problématique : terminaux familiaux, téléviseurs, appareils domotiques, VPN de travail |
| Méthode de retour | Avez-vous préparé des captures d'écran avant modification, le mot de passe d'administration, la méthode d'initialisation et les moyens de contacter la famille |

## Vérifications après la configuration

L'adresse ne doit pas chevaucher celle du routeur. La plage couramment utilisée à la maison `192.168.x.x` varie selon le nombre d'équipements et la présence de répéteurs entre les pièces ; ne vous fiez pas aux suppositions, consultez la valeur dans l'interface d'administration.

Pour la plage DHCP, par exemple si l'attribution automatique va de `100` à `200`, placez les adresses fixes dans la plage `2` à `99`. Les placer juste à la limite augmente le risque de collision lors d'un élargissement de la plage. De plus, une absence de réponse à `ping` ne signifie pas que l'adresse est libre : un équipement éteint ne répond pas. Vérifiez via la liste et les enregistrements.

Pour les enregistrements, notez non seulement le nom de l'équipement mais aussi l'adresse MAC. Le nom peut changer, mais l'adresse MAC reste en principe identique et est nécessaire pour la réservation DHCP. Un tableur ou une feuille suffit ; conservez-la avec le schéma de réseau et gardez une copie dans le cloud.

Effectuez les modifications une à une, à un moment où la famille ne travaille ni ne regarde la télévision. Modifier l'adresse LAN du routeur coupe d'un coup les équipements fixes et les imprimantes qui en dépendent ; procédez avec prudence. Si l'interface d'administration propose une fonction d'exportation, enregistrez-la ; sinon, prenez des captures d'écran de chaque écran avant modification. Le bouton d'initialisation peut obliger à refaire la configuration de connexion au fournisseur d'accès, alors vérifiez à l'avance que vous disposez des informations nécessaires.

Après la modification, ouvrez `ipconfig` (Windows) ou les paramètres réseau (macOS) sur le PC pour vérifier que l'adresse souhaitée est bien appliquée. Testez ensuite l'accès à Internet, l'imprimante, le dossier partagé du NAS et le VPN de travail dans cet ordre, puis mettez à jour les enregistrements.

## Résumé

- Avant de commencer, décidez des équipements à fixer et de la plage DHCP, et réservez une plage pour les adresses fixes en dehors de l'attribution automatique
- Avant d'utiliser une adresse, vérifiez qu'elle n'est pas déjà utilisée, et consignez le nom de l'équipement, l'adresse MAC et la date de configuration sur une seule feuille
- Modifiez une adresse à la fois, préparez l'impact et la méthode de retour avant de configurer, et mettez à jour les enregistrements après la modification

## Références

- Agence des consommateurs « Loi sur l'affichage des prix, etc. » : [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (vérifié le : 2026-12-12)
- Ministère de la Santé, du Travail et des Affaires sociales « Directives pour promouvoir l'introduction et la mise en œuvre appropriées du télétravail » : [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (vérifié le : 2026-12-12)
