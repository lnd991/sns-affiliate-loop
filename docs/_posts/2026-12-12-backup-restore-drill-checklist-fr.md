---
layout: post
title: "Liste de contrôle de la restauration de sauvegarde"
description: "Pour protéger les données de PC et de cloud, confirmez la cible de sauvegarde, le lieu de stockage, la fréquence, les générations, le test de restauration, la clé, l'enregistrement et l'amélioration en cas d'échec."
category: device
translation_key: backup-restore-drill-checklist
lang: fr
permalink: /fr/2026/12/12/backup-restore-drill-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-452.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B08N4TY6RV/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Le fait d'avoir une configuration de sauvegarde et le fait de pouvoir revenir aux données nécessaires sont deux choses différentes. Le test de restauration consiste à revenir aux données actuelles vers un autre endroit sans les endommager, à ouvrir le fichier et à vérifier le contenu et les autorisations.

## Cible et objectif

| Élément | À confirmer |
| --- | --- |
| Données importantes | Emplacement du travail, de la facturation, des contrats, des qualifications, des comptes familiaux, des photos, des documents clients, des projets en cours, des informations de récupération des mots de passe |
| Données exclues | Indiquez clairement ce qui n'est pas sauvegardé, ce qui est enregistré dans un autre système et ce qui ne peut être récupéré |
| Période acceptable en cas de perte | Jusqu'à quel moment souhaitez-vous revenir. Immédiatement après modification, la veille, la semaine dernière ou la version finale |
| Temps d'arrêt acceptable | Temps acceptable pour récupérer les données et reprendre le travail. Séparez le chiffre des résultats confirmés et des exigences |
| Fréquence de conservation | Automatique ou manuelle, quotidienne ou hebdomadaire, lors de modifications, avant envoi, etc. Les deux, la version la plus récente et les anciennes générations |
| Période de rétention | Combien de générations, combien de jours, combien de mois conserver. Période jusqu'à la découverte d'une suppression par erreur ou d'une sauvegarde corrompue |
| Lieu de stockage | À l'intérieur du PC, externe, NAS, cloud, autre service. Une seule panne ne doit pas tout faire perdre simultanément |

L'IPA, dans sa « règle 3-2-1 » pour les données importantes, recommande de vérifier de conserver les données en 3 exemplaires, sur 2 types de supports différents, et d'en garder 1 hors site. Interprétation : 1 donnée opérationnelle + 2 sauvegardes. Ajustez selon les exigences de l'organisation et le risque acceptable.

## Vérification de l'état de la sauvegarde

1. Confirmez la date et l'heure de la dernière réussite, les journaux d'échec, les dossiers cibles, les applications cibles, les paramètres d'exclusion, la capacité et l'état de l'exécution automatique.
2. Distinguez si la sauvegarde est « exécutée » ou « restaurable ». Ne vous arrêtez pas au seul succès des journaux.
3. Vérifiez que la version la plus récente et une version légèrement plus ancienne sont toutes deux lisibles. Vérifiez si vous pouvez faire face à une suppression par erreur ou à une corruption de fichier.
4. En cas de chiffrement, confirmez le lieu de stockage et le moyen d'obtenir la clé de restauration, le mot de passe et le code de récupération. Évitez l'état où la clé n'est placée que sur le support perdu lui-même.
5. Confirmez les paramètres de partage, l'authentification, la capacité, l'achèvement de la synchronisation, le stockage hors ligne et le retrait régulier pour le cloud, le NAS et le disque externe.
6. Confirmez si le traitement des informations personnelles, des informations commerciales et des contrats, la période de conservation et l'élimination sécurisée sont conformes aux règlements de l'organisation.

## Procédure de test de restauration

1. Choisissez un fichier important pour le test. Dans la mesure du possible, incluez un fichier modifié récemment, un format complexe, un gros fichier et un fichier nécessitant des autorisations.
2. Sans déplacer l'original avant le test, définissez la destination de restauration comme un dossier vide séparé, un autre disque, un autre PC ou un autre compte. N'écrasez pas l'original.
3. Restaurez le fichier depuis la sauvegarde, ouvrez le fichier restauré et vérifiez si l'édition, l'enregistrement, le lancement des applications nécessaires, les liens, les pièces jointes et les autorisations sont utilisables.
4. Comparez le contenu, la date de mise à jour, la taille, les pièces jointes, les images, les tableaux, les commentaires et les versions nécessaires du fichier choisi pour voir s'ils manquent. Dans la mesure du possible, utilisez une somme de contrôle ou un outil de comparaison. Ne communiquez que la portée du contenu comparé.
5. Enregistrez à quel moment vous êtes revenu. Si ce n'est pas la version la plus récente, confirmez la portée des modifications perdues.
6. Enregistrez la cible ayant échoué, l'erreur, les causes présumées, la réponse et la prochaine date de test. Si vous ne pouvez pas confirmer, ne considérez pas cela comme réussi.
7. Supprimez en toute sécurité selon la méthode de l'organisation les données de restauration et les données de test créées lors du test, sans les mélanger à l'original.

## Conditions pour éviter les échecs

- Il y a une sauvegarde, mais ni l'ouverture ni le contenu n'ont été vérifiés.
- La sauvegarde et l'original se trouvent sur le même disque, le même compte et dans la même portée d'influence du même ransomware.
- Seule la version la plus récente est restaurée, sans génération ancienne pour une suppression par erreur ou un fichier corrompu.
- Le mot de passe principal du gestionnaire de mots de passe, l'authentification et les informations de récupération sont omis de la cible de sauvegarde.
- La « corbeille » ou la suppression par synchronisation du cloud, la sauvegarde immuable, un autre service et le hors site sont confondus.
- Écraser la production lors du test, ou mélanger les données de test dans la production.
- La procédure de restauration n'existe que dans la mémoire d'une personne spécifique.

## Résumé

Laissez non pas le fait qu'une sauvegarde existe, mais que les données nécessaires puissent être ramenées, au moment décidé, à l'endroit décidé, selon la procédure vérifiée. Enregistrez les résultats du test et ce qui doit être corrigé ensuite, et répétez régulièrement.

## Références

- Agence indépendante pour la promotion des technologies de l'information « Mesures de sécurité de l'information au quotidien — Sauvegarde régulière et règle 3-2-1 » : [Page](https://www.ipa.go.jp/security/anshin/measures/everyday.html) (vérifié le : 2026-12-12)
- JPCERT Coordination Center « FAQ à lire si vous subissez une attaque de ransomware par intrusion — Récupération des dommages » : [Page](https://www.jpcert.or.jp/magazine/security/ransom-faq.html) (vérifié le : 2026-12-12)
