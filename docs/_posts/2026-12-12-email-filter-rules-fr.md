---
layout: post
title: "Règles de filtrage des e-mails professionnels — de la conception des dossiers à l'ordre des règles"
description: "Lors de l'organisation des e-mails professionnels avec des dossiers ou des étiquettes, organisez la procédure pour décider d'abord de la conception de la classification, créer des règles basées sur le domaine de l'expéditeur et l'objet, tester l'ordre et la portée d'application, et distinguer les e-mails qui peuvent être automatisés de ceux qui doivent être lus par une personne."
category: business
lang: fr
permalink: /fr/2026/12/12/email-filter-rules/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-844.svg
translation_key: email-filter-rules
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%93%E3%82%B8%E3%83%8D%E3%82%B9%E3%83%A1%E3%83%BC%E3%83%AB&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Lorsque les demandes, factures, livraisons et notifications se rassemblent dans la même boîte de réception, les e-mails à lire se perdent. Organisez l'ordre pour décider d'abord de la classification, créer des règles restreintes et les tester.

## Décider d'abord de la conception des dossiers

Gmail utilise des « étiquettes », Outlook utilise des « dossiers » pour diviser. Les étiquettes de Gmail diffèrent des dossiers (aide Gmail). Décidez d'abord grossièrement de 4 systèmes :

- Partenaires commerciaux : par nom d'entreprise
- Projets : travaux en cours
- Administration : factures, contrats, taxes, banque
- Reçus et notifications : choses à lire seulement

Les noms de projets sont unifiés sous la forme « 2026_12_NomDuClient_Production » avec l'année, le mois et le partenaire. Ne divisez pas trop dès le début, maintenez à 10-15 dossiers maximum.

## Créer des conditions basées sur le domaine de l'expéditeur et l'objet

Les conditions sont faciles à gérer avec la combinaison de « de qui » et « mots de l'objet ». Si le domaine du partenaire commercial est example.co.jp, combinez from:(@example.co.jp) avec subject:(facture OR devis). Comme l'écriture des objets en japonais varie (« facture », « demande de facture », « devis », « livraison »), alignez les différentes écritures avec OR.

Dans Gmail, essayez les conditions dans la boîte de recherche, regardez les résultats, puis appuyez sur « Créer un filtre ». Les opérateurs de recherche from:, subject:, has:attachment, filename:pdf, etc. peuvent être utilisés. Dans Outlook, créez une nouvelle règle dans « Paramètres » → « Courrier » → « Règles », avec « Expéditeur » ou « Objet » comme condition et « Déplacer vers le dossier » comme action.

## Éviter le tri excessif

Si vous triez uniquement par expéditeur, les infolettres, notifications automatiques, factures et réponses de la même entreprise entrent tous au même endroit. Réduisez la cible de déplacement, et gardez les e-mails suivants dans la boîte de réception :

- Ceux pour lesquels une réponse ou un jugement est nécessaire dans un projet en cours
- Ceux concernant des modifications de contrat, de montant, de délai
- Ceux d'un premier contact
- Les notifications de paiement, de banque, d'impôt, de procédure juridique
- Ceux contenant des informations personnelles ou des pièces jointes

Ne utilisez pas de règles pour le jugement de courrier indésirable ou la suppression, mais laissez-les aux fonctions du service et au blocage de l'expéditeur. Ne créez pas non plus de règles de transfert, sauf si vous avez un objectif clair, car elles peuvent entraîner des fuites ou des envois erronés d'informations. L'aide de Gmail indique également que les filtres de transfert ne s'appliquent qu'aux nouveaux e-mails. Si nécessaire, confirmez le destinataire et les autorisations, et envoyez par une méthode sécurisée. Pour la vérification avant l'envoi, consultez Vérification pour prévenir l'envoi erroné d'e-mails.

## Utiliser la lecture et le non-lecture, l'archivage de manière distincte

L'action de tri n'est pas seulement « déplacer ».

- Reçus et notifications : déplacer vers l'étiquette ou le dossier, et marquer comme lu
- Factures et réponses en attente : déplacer mais laisser comme non lu, et garder jusqu'au traitement
- Infolettres à lire seulement : sortir de la boîte de réception et archiver, et consulter par étiquette uniquement lorsque nécessaire

Dans le filtre Gmail, la lecture/non-lecture et l'archivage peuvent également être sélectionnés comme actions, et Outlook combine « Déplacer vers le dossier » et « Marquer comme lu ». Gardez les e-mails dont vous pourriez ne pas prendre conscience comme non lus.

## Vérifier l'ordre et tester

Les règles Outlook sont appliquées de haut en bas dans la liste, et si « Arrêter le traitement d'autres règles » est activé, seule la première règle correspondante est exécutée (aide Microsoft). Placez les conditions spécifiques en haut, et les conditions larges en bas.

Après la configuration, vérifiez dans l'ordre suivant :

1. Envoyer un e-mail de test avec un objet et un expéditeur modifiés à soi-même
2. Avant d'appliquer aux e-mails existants, vérifier si la cible dans les résultats de recherche n'est pas trop nombreuse
3. Pendant 1 semaine, vérifier quotidiennement la destination du déplacement et la non-lecture, et en cas de mauvais tri, rétrécir les conditions ou arrêter la règle

## Remplacer les dossiers par la recherche lorsque trop de dossiers

Il existe des cas où la recherche est plus rapide que de chercher « où j'ai mis cela ».

- from:partenaire.co.jp subject:facture
- has:attachment filename:pdf newer_than:30d
- label:reçus after:2026/01/01

Pour la recherche en japonais, faites attention aux variations d'écriture du nom de l'entreprise (présence ou absence de « Kabushiki Kaisha », plein et demi-cadenas), et essayez avec l'écriture réelle reçue. Conservez dans un mémo les recherches fréquemment utilisées. Une fois par mois, révisez le nombre d'e-mails de chaque dossier et les règles qui déplacent trop. N'augmentez les dossiers de reçus et de factures que pendant les périodes de déclaration de revenus et de facturation, et revenez à la normale une fois calmées.

## Résumé

- Décidez d'abord de la classification en 4 systèmes, et unifiez les noms
- Combinez le domaine de l'expéditeur et l'objet avec OR
- Pour les e-mails importants, déplacez-les seulement et laissez-les comme non lus
- Créez des conditions étroites d'abord, et testez pendant 1 semaine

あわせて読みたい: [Astuces de recherche et de tri des e-mails — utiliser les étiquettes et les conditions de recherche de manière distincte](/sns-affiliate-loop/2026/12/15/email-folder-organization/)

## Références

- Aide Gmail « Créer une règle de filtrage pour les e-mails » : [Page](https://support.google.com/mail/answer/6579?hl=ja) (vérifié le : 2026-12-12)
- Aide Gmail « Créer et gérer des étiquettes dans Gmail » : [Page](https://support.google.com/mail/answer/118708?hl=ja) (vérifié le : 2026-12-12)
- Aide Gmail « Affiner les recherches dans Gmail » : [Page](https://support.google.com/mail/answer/7190?hl=ja) (vérifié le : 2026-12-12)
- Support Microsoft « Gérer les messages électroniques à l'aide de règles dans Outlook » : [Page](https://support.microsoft.com/en-us/office/manage-email-messages-by-using-rules-c24f5dea-9465-4df4-ad17-a50704d66c59) (vérifié le : 2026-12-12)
