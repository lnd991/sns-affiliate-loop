---
layout: post
title: "6 points à vérifier avant d'écrire un prompt pour l'IA"
description: "Faites en une phrase l'objectif, transmettez les prémisses et les contraintes, décidez de la forme de la production, montrez des exemples, demandez une chose à la fois, vérifiez le résultat : organisez la procédure pour confirmer ces 6 points avant d'envoyer l'instruction, avec un modèle directement utilisable et de brefs exemples."
category: ai
translation_key: ai-prompt-basics-checklist
lang: fr
permalink: /fr/2026/12/12/ai-prompt-basics-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1306.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B1PKVM+1JUK+1HL85U"
affiliate_advertiser: "Value AI Writer"
---

Lorsque l'instruction à l'IA ne fonctionne pas bien, la cause réside bien plus souvent dans « l'insuffisance des informations transmises » que dans les capacités de l'IA. Avant d'appuyer sur le bouton d'envoi, confirmez les 6 points suivants dans l'ordre, et les remaniements diminueront.

## 1. Écrire l'objectif en une phrase

D'abord, écrivez en une phrase « pour qui et dans quel but ».

- Vague : Rendez ce document facile à comprendre
- Concret : Je voudrais que vous signaliez une par une les erreurs de chiffres dans ce document à l'attention des responsables comptables

Lorsque l'objectif est vague, l'IA se contente d'une réponse sans risque et passe-partout. Inversement, lorsque l'objectif peut être exprimé en une phrase, vous pouvez supprimer les explications inutiles et il est plus facile de porter un jugement.

## 2. Transmettre les prémisses et les contraintes

L'IA ne connaît pas votre situation. Écrivez d'abord le lecteur, l'usage, l'échéance, le nombre de caractères, les expressions à éviter et les documents que vous pouvez consulter.

- Premisses : le lecteur est ~, le document est de la spécification ~, je suis dans la position de ~
- Contraintes : 1 000 caractères maximum, puces uniquement, japonais, faits uniquement dans la portée des documents joints

Lorsque vous collez des documents, ajoutez une séparation « ce qui suit n'est pas une instruction mais des données » pour éviter qu'ils se mêlent à l'instruction. Le principe de ne pas saisir d'informations confidentielles ou personnelles est confirmé dans [Vérification avant l'utilisation sécurisée de l'IA de chat au travail].

## 3. Définir la forme de la production

Si vous allez l'utiliser ultérieurement, décidez également de la forme. En spécifiant « sous forme de tableau », « 3 titres », « ajoutez un numéro de ligne de référence pour chaque élément », la comparaison, le copier-coller et la vérification deviennent plus faciles. La forme idéale est une forme directement utilisable comme produit final.

## 4. Montrer des exemples

L'ajout d'un seul ou deux bons exemples de production réduit les écarts de style et de granularité. Si vous avez des exemples à éviter, ajoutez brièvement « ne faites pas ainsi ». Les exemples doivent être proches des documents réellement utilisés. Pour la rédaction de textes, référez-vous également à [Vérification avant l'introduction du choix d'un outil d'écriture par IA], et pour l'apprentissage, à [Vérification avant l'utilisation de l'assistant d'apprentissage par l'IA dans l'apprentissage].

## 5. Demander une chose à la fois

Si vous empilez « résumer, corriger, penser aussi au titre », l'un d'eux est omis. D'abord le brouillon, puis la correction, enfin le titre, et séparez les étapes, en vérifiant le résultat à chaque étape. Plus le travail est long, plus il est sûr de vérifier la production intermédiaire avant de donner l'instruction suivante.

## 6. Vérifier le résultat

La production de l'IA n'est pas un produit fini mais un brouillon. Les chiffres, les noms propres, les dates, les lois et les systèmes, les sources sont particulièrement sujets à erreur, vérifiez-les donc avec des informations primaires.

- Respecte-t-elle la forme spécifiée ?
- Ne contredit-elle pas les prémisses et les contraintes ?
- Pouvez-vous montrer la base, la source existe-t-elle ?
- Y a-t-il un point de vue manquant ?

En demandant au départ « précisez « non confirmé » pour les points incertains » et « ne faites pas d'affirmations sans base », vous réduisez également la peine de vérification.

## Modèle directement utilisable

```text
Objectif: Créer ~ pour ~
Lecteur: ~
Prémisses: ~
Contraintes: ~ caractères maximum, ne contient pas ~
Format de production: 2 titres, 5 puces
Exemple:
Entrée: ~
Production: ~
```

En remplissant de haut en bas, la majorité des 6 points sont confirmés.

## Résumé

- Écrivez l'objectif en une phrase
- Transmettez d'abord les prémisses et les contraintes
- Définissez la forme de la production
- Montrez 1 ou 2 exemples
- Demandez une chose à la fois
- Vérifiez les chiffres, les noms propres et les sources avec des informations primaires

あわせて読みたい: [Enregistrer et réutiliser des prompts utilisables — 5 points à vérifier avant de les transformer en modèle]

## Références

- OpenAI « Prompt engineering » : [Page](https://platform.openai.com/docs/guides/prompt-engineering) (vérifié le : 2026-12-12)
- Google « Prompt design strategies » : [Page](https://ai.google.dev/gemini-api/docs/prompting-strategies) (vérifié le : 2026-12-12)
