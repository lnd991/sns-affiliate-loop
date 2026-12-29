---
layout: post
title: "Liste de contrôle de vérification avant d'utiliser la traduction par IA"
description: "Avant de confier le texte original à la traduction par IA, organisez la procédure pour confirmer dans l'ordre la manière de transmettre l'original, la désignation de la terminologie et du style, la vérification des noms propres et des chiffres, la traduction inverse, les expressions culturelles et la révision finale par une personne."
category: ai
translation_key: ai-translation-review-checklist
lang: fr
permalink: /fr/2026/12/12/ai-translation-review-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1307.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B1PKVM+1JUK+1HL85U"
affiliate_advertiser: "Value AI Writer"
---

La traduction par IA peut créer rapidement des brouillons de documents et de courriels, mais des manques de sens, des fluctuations terminologiques et des expressions peu naturelles subsistent. Pour les documents envoyés à des partenaires commerciaux ou les textes publiés, décider de l'ordre de vérification avant l'utilisation réduit les omissions. Le choix de l'outil se réfère à [Vérification avant l'introduction du choix d'un outil d'écriture par IA], et la gestion des informations confidentielles à [Vérification avant l'utilisation sécurisée de l'IA de chat au travail].

## 1. Décider de l'objectif et du lecteur

- Brouillon à usage interne, document destiné au client ou article publié
- Le lecteur est-il une personne versée dans ce domaine ou quelqu'un qui lit pour la première fois
- Où se trouvent les parties où l'erreur n'est pas permise, comme les montants, les dates, les conditions de contrat, les instructions liées à la sécurité

Décidez d'abord s'il s'agit d'un « brouillon ou d'un produit fini ».

## 2. Transmettre l'original tel quel

- Transmettez sans briser la structure des titres, paragraphes, tableaux et puces
- Ajoutez le contexte avant et après, ainsi que l'explication de la signification des termes
- Séparez clairement l'instruction et l'original, comme « Voici l'original »
- Pour les longs documents, divisez-les par section, mais ajoutez à chaque fois le même glossaire
- Ne corrigez pas les fautes de frappe de l'original de votre propre chef. Si une modification change le sens, confirmez avec l'auteur

Ne collez pas telles quelles les informations confidentielles et personnelles ; remplacez-les ou utilisez un outil dont le contrat n'autorise pas l'apprentissage.

## 3. Désigner la terminologie et le style

- Décidez des termes à traduire et des termes à ne pas traduire (noms de produits, code, URL)
- Unifiez la traduction des mêmes termes (exemple : workspace est « ワークスペース »)
- Désignez le style (style desu/masu ou da/dearu, niveau de politesse, première personne)
- Désignez le format de production et l'écriture (conserver le Markdown, 13 décembre 2026, 1 000 yens)

L'API DeepL peut fixer les expressions avec des glossaires, des règles de style et des mémoires de traduction, et Google Cloud Translation peut également désigner la traduction des noms de produits et des termes ambigus avec des glossaires.

Exemple de demande :

> Veuillez traduire le japonais suivant en anglais. Le lecteur est un partenaire commercial à l'étranger, dans un style de document commercial poli. Unifiez « devis » en « quotation » et « livraison » en « delivery », et ne modifiez pas les montants, les dates et les numéros de modèle. Ne traduisez pas les URL et les noms de produits, et ajoutez « [à confirmer] » pour les points incertains.

## 4. Vérifier les noms propres et les chiffres

Ne vous contentez pas de lire la traduction ; vérifiez un par un en la comparant à l'original.

| Élément à vérifier | Endroit à regarder |
| --- | --- |
| Noms de personnes, noms d'entreprises, noms de produits | L'écriture n'a-t-elle pas changé, correspond-elle à l'écriture officielle |
| Numéros de modèle, codes, URL | Sont-ils traduits, les symboles ne manquent-ils pas |
| Montants, pourcentages | Les chiffres, les points décimaux, les symboles de devise, les pleins et les demi-cadrats n'ont-ils pas changé |
| Dates, périodes | L'ordre des dates, l'avant et l'après de l'échéance, le jour de la semaine ne sont-ils pas décalés |
| Négations, conditions | « Ne pas faire » et « dans le cas de » ne sont-ils pas inversés |

Recherchez les mêmes valeurs dans l'original et la traduction pour les chiffres, et confirmez l'écriture des noms de personnes et des produits sur le site officiel.

## 5. Vérifier par la traduction inverse

La traduction inverse consiste à traduire à nouveau la traduction dans la langue d'origine, et à voir si le sens correspond à l'original.

- Ne le faites que pour les paragraphes importants tels que les contrats, les montants, les procédures
- Vérifiez que le sujet, la négation, la condition, le temps et la quantité n'ont pas changé
- Il n'est pas nécessaire que le texte soit exactement le même que l'original. Cherchez l'écart de sens
- N'en faites pas usage pour juger du style et du naturel

Pour les parties décalées, retournez à l'original pour retraduire, ou confirmez avec une personne.

## 6. Examiner les expressions culturelles

- Pour les proverbes et les expressions idiomatiques, expliquez le sens ou remplacez-les par une expression proche
- Pour les salutations saisonnières, les événements et les expressions religieuses, confirmez qu'elles conviennent à la culture du lecteur
- Pour les titres honorifiques et les modes d'appel, alignez-vous sur les coutumes locales, y compris l'ordre des noms
- Pour les exemples, les blagues et les slogans publicitaires, ne traduisez pas littéralement mais donnez la priorité à l'intention
- Confirmez que les couleurs, les chiffres et les animaux n'ont pas d'autre signification associative

En cas de doute, faites expliquer à l'IA « comment cette expression sera transmise au lecteur local » et laissez une personne juger.

## 7. Révision finale par une personne

- Une personne capable de lire à la fois l'original et la traduction confirme les erreurs de sens, les omissions et les suppléments superflus
- Vérifiez que la terminologie et le style sont unifiés, et que l'expression ne pose aucun problème pour l'envoi ou la publication
- Renvoyez les termes traduits arrêtés dans le glossaire, et enregistrez qui a corrigé quoi

L'ISO 17100:2015 est une norme qui définit les exigences de qualité des services de traduction ; la production brute de la traduction automatique en est exclue. Traitez la traduction de l'IA comme un brouillon, et utilisez-la après une révision par une personne.

## Résumé

- Décidez de l'objectif et du lecteur, et partez du principe qu'une personne révisera finalement
- Transmettez l'original en préservant la structure et le contexte, et désignez la terminologie, le style et l'écriture
- Vérifiez les noms propres et les chiffres en les comparant à l'original
- Utilisez la traduction inverse pour confirmer l'écart de sens, non pour juger du style
- Pour les expressions culturelles, vérifiez jusqu'à comment elles seront transmises au lecteur local

## Références

- ISO « ISO 17100:2015 Translation services — Requirements for translation services » : [Page](https://www.iso.org/standard/59149.html) (vérifié le : 2026-12-12)
- DeepL « API Documentation » : [Page](https://developers.deepl.com/docs) (vérifié le : 2026-12-12)
- Google Cloud « Creating and using glossaries (Advanced) » : [Page](https://cloud.google.com/translate/docs/advanced/glossary) (vérifié le : 2026-12-12)
