---
layout: post
title: "Vérifier le chiffrement des fichiers et des terminaux professionnels"
description: "Pour rendre difficile la lecture du contenu même si un ordinateur portable ou une clé USB est perdu, vérifiez dans l'ordre le chiffrement complet du terminal et par fichier, la conservation de la clé de récupération, la méthode d'envoi au client et ce que le chiffrement ne peut pas empêcher."
category: business
lang: fr
permalink: /fr/2026/12/12/file-encryption-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-845.svg
translation_key: file-encryption-checklist
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E6%9A%97%E5%8F%B7%E5%8C%96%20USB%E3%83%A1%E3%83%A2%E3%83%AA&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Dans le télétravail ou l'activité secondaire, les documents clients, les factures et les fichiers de projet en cours ont tendance à se concentrer sur un seul ordinateur portable ou une clé USB. Le chiffrement protège le contenu lorsque le terminal est perdu ou volé, mais il ne remplace pas la vérification avant la sauvegarde ou le partage.

### 1. Vérifier le chiffrement complet du terminal

Sous Windows, « BitLocker » ou « Chiffrement de l'appareil », et sous Mac, « FileVault » sont les fonctions qui chiffrent l'ensemble du disque. Confirmez dans les paramètres que la fonction est activée et que le chiffrement est terminé. Microsoft recommande de toujours sauvegarder la clé de récupération après avoir activé BitLocker. La clé de récupération est un nombre à 48 chiffres, et sans elle, l'accès au lecteur peut devenir impossible.

### 2. Conserver la clé de récupération et le mot de passe en dehors du terminal

Si vous conservez la clé de récupération uniquement dans le terminal chiffré, vous ne pourrez pas la récupérer au moment crucial. Sachez où elle est stockée : compte Microsoft, compte professionnel ou scolaire, papier imprimé, clé USB, etc., et conservez-la également dans un gestionnaire de mots de passe. Essayez de la récupérer avant d'en avoir besoin.

### 3. Utiliser le chiffrement par fichier selon le cas

Pour l'envoi par e-mail ou l'utilisation sur un support externe, utilisez une archive chiffrée avec mot de passe (7-Zip, etc.) ou un conteneur chiffré (VeraCrypt, etc.). Le mot de passe doit être une longue phrase plutôt qu'un mot court, ce qui est plus facile à retenir et difficile à deviner. L'IPA recommande de mélanger majuscules, minuscules, chiffres et symboles, d'au moins 10 caractères, et de ne pas les réutiliser. Selon l'outil, le nom de fichier peut ne pas être caché, donc vérifiez si c'est le contenu ou le nom qui est protégé.

### 4. Vérifier le stockage cloud et la clé USB

Pour le stockage cloud, vérifiez non seulement le chiffrement lors de l'enregistrement, mais aussi la portée, les droits et la durée de validité des liens de partage. Pour les fichiers hautement confidentiels, chiffrez-les vous-même avant l'envoi, ce qui réduit les dommages en cas de mauvaise configuration de partage. Pour les clés USB, utilisez un type chiffré ou un contenant chiffré, et ne connectez pas les supports dont le propriétaire est inconnu. L'IPA met également en garde sur la manipulation des supports externes.

### 5. Lors de l'envoi au client

Envoyez le fichier chiffré par e-mail ou cloud, et transmettez le mot de passe par un autre canal : téléphone, chat, SMS, etc. Il est de base de ne pas mettre le fichier et le mot de passe dans le même e-mail. Vérifiez le nom, le nom de l'entreprise et l'adresse e-mail du destinataire, et définissez une durée de validité pour le lien. Demandez au destinataire de confirmer l'ouverture, et demandez la suppression des copies inutiles. La procédure pour traiter les informations clients est résumée dans Vérification avant l'introduction de la procédure de vérification pour le traitement des informations clients et personnelles lors du télétravail.

### 6. Ce que le chiffrement ne peut pas protéger

Le chiffrement est un mécanisme qui rend difficile la lecture d'un terminal éteint ou d'un disque volé. Il n'est pas efficace contre un écran laissé ouvert après connexion, les logiciels malveillants ou les enregistreurs de frappe, les mots de passe faibles, ou le phishing. Des copies en texte clair peuvent rester dans les e-mails envoyés, les fichiers temporaires, les téléchargements, les dossiers de synchronisation et les sauvegardes. Ne vous fiez pas uniquement au chiffrement, combinez le verrouillage d'écran, les mises à jour et l'authentification multifacteur.

### 7. Avant la mise au rebut ou la revente

Sauvegardez les données nécessaires, déconnectez-vous des comptes, puis initialisez et éliminez selon la procédure officielle du fabricant ou de l'OS. Même si chiffré, ne revendez pas tel quel, effectuez la procédure de suppression des données. Le flux détaillé est référencé à Vérification avant l'introduction de l'élimination sûre des informations de télétravail et de la suppression du partage.

## Résumé

- Confirmez que BitLocker ou FileVault du terminal est activé, et conservez la clé de récupération en dehors du terminal
- Chiffrez les fichiers à envoyer et transmettez le mot de passe par un autre canal
- Vérifiez la portée de partage du cloud et le propriétaire de la clé USB
- Identifiez les voies de fuite que le chiffrement ne peut pas empêcher
- Effectuez la procédure de sauvegarde et d'initialisation pour la mise au rebut ou la revente

## Références

- Microsoft « Aperçu de BitLocker » : [Page](https://support.microsoft.com/ja-jp/windows/security/encryption/bitlocker-overview) (vérifié le : 2026-12-12)
- Microsoft « Rechercher la clé de récupération BitLocker » : [Page](https://support.microsoft.com/ja-jp/windows/security/encryption/find-your-bitlocker-recovery-key) (vérifié le : 2026-12-12)
- Apple « Aperçu de FileVault » : [Page](https://support.apple.com/ja-jp/guide/deployment/dep82064ec40/web) (vérifié le : 2026-12-12)
- Agence nationale d'évaluation et de test des produits (IPA) « Mesures de sécurité des informations dans la vie quotidienne » : [Page](https://www.ipa.go.jp/security/anshin/measures/everyday.html) (vérifié le : 2026-12-12)
- Commission de protection des informations personnelles « Points d'attention concernant les cas de fuite d'informations personnelles liés au télétravail » : [Page](https://www.ppc.go.jp/news/careful_information/telework/) (vérifié le : 2026-12-12)
