---
layout: post
title: Sauvegarde et restauration du PC en télétravail — protéger les données et se préparer aux incidents soudains
description: "Pour protéger les données du PC utilisé en télétravail, nous organisons les procédures de sauvegarde et de restauration du système. D'après les fonctions de sauvegarde et les outils de restauration de Microsoft, nous expliquons de la configuration initiale à la gestion des incidents."
category: device
translation_key: iteration-081-home-office-backup
lang: fr
permalink: /fr/2026/12/09/iteration-081-home-office-backup/
date: "2026-12-09 00:00:00 +0900"
image: /assets/img/post-081.svg
sponsor_unit: dx
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: PC WRAP
affiliate_variant: dx
affiliate_label: PC WRAP 公式サイトで在庫・価格を確認する
head_cta_text: 公式サイトで料金・在庫を確認する →
head_cta_variant: default
---




Pour protéger les données du PC utilisé en télétravail, nous organisons les procédures de sauvegarde et de restauration du système. Windows 11 dispose de fonctions de sauvegarde utilisables dès la configuration initiale. Ici, nous organisons, d'après les directives de Microsoft, la configuration de sauvegarde préalable et les procédures de restauration en cas de problème système. Cette édition française ne contient pas le lien d'affiliation de l'édition japonaise.

## Les types de sauvegarde et leur objectif

- **Sauvegarde de fichiers** : enregistre les données personnelles telles que les documents, les images et les vidéos. Elle convient pour protéger les données contre les suppressions accidentelles, les infections par virus et les pannes matérielles.
- **Image système** : enregistre en bloc les fichiers système de Windows, les applications installées, les paramètres et le registre. En cas de panne physique du disque dur ou de corruption du système, une seule restauration permet de revenir à l'environnement précédent.

## La procédure de configuration

1. **Réserver un espace de stockage**
   - Enregistrez sur un disque dur externe ou un NAS. Si la capacité de stockage représente 2 à 3 fois les données utilisées, vous avez de la marge.
2. **Activer l'historique des fichiers**
   - Depuis « Paramètres » → « Système » → « Stockage » → « Historique des fichiers », sélectionnez un lecteur externe et activez-le. Les principaux dossiers — Documents, Images, Musique et Bureau — sont alors enregistrés automatiquement.
3. **Créer une image système**
   - Depuis « Système et sécurité » → « Sauvegarde et restauration » dans le Panneau de configuration, cliquez sur « Créer une image système ». Sélectionnez le lecteur de destination et lancez la création. Une création régulière est recommandée.

## La procédure de restauration en cas de problème

1. **Préparer un disque de réparation du démarrage**
   - Si vous exécutez « Créer un disque de réparation système » lors de la création de l'image système, cela pourra vous sauver lorsque le PC ne démarre plus.
2. **Restauration depuis la sauvegarde**
   - Redémarrez le PC et avancez, avec F11 ou Maj + bouton d'alimentation, dans « Dépannage » → « Options avancées » → « Récupération d'image système ». Restaurez en suivant les étapes affichées.
3. **Restauration depuis l'historique des fichiers**
   - Depuis « Paramètres » → « Mise à jour et sécurité » → « Sauvegarde » → « Historique des fichiers », cliquez sur « Restaurer les fichiers personnels », sélectionnez les fichiers nécessaires depuis la destination d'enregistrement et restaurez-les.

À titre complémentaire, consultez aussi [la mise à jour et la maintenance du PC en télétravail](/sns-affiliate-loop/fr/2026/12/09/iteration-079-home-office-pc-maintenance/) et [l'organisation des tiroirs du bureau](/sns-affiliate-loop/fr/2026/12/09/iteration-103-home-office-drawer-organization/).

## Résumé

- Préparez à la fois une sauvegarde de fichiers et une image système selon l'importance des données
- Choisissez comme destination un périphérique externe, séparé du PC lui-même
- Créez le disque de réparation du démarrage dès que possible
- Définissez un calendrier de vérification et de création régulières

## Références

- Microsoft « Sauvegarde et restauration de Windows 11 » : [Page](https://www.microsoft.com/ja-jp/windows/windows-11-specifications) (vérifié le 2026-12-09)
- Microsoft « Fin du support de Windows 10, Windows 8.1 et Windows 7 » : [Page](https://www.microsoft.com/ja-jp/windows/end-of-support) (vérifié le 2026-12-09)
