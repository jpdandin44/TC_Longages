---
project: TC_Longages
document_type: operating-guide
title: Numéro de version du site
status: active
version: git
created: 2026-12-21
updated: 2026-12-21
owner: jpdandin
tags: [livraison, versions, cockpit]
---

# Numéro de version du site

Le numéro du site est dans [`version.json`](../version.json), à la racine du dépôt. Il part de **1.0.0** le 21 décembre 2026, comme les applications AVEREO.

| Changement | Exemple |
| --- | --- |
| Correction | 1.0.0 → 1.0.1 |
| Nouvelle fonction | 1.0.1 → 1.1.0 |
| Refonte | 1.1.0 → 2.0.0 |

## Ce qui oblige à l'augmenter

Toute PR qui modifie le site livré : `drupal/web/` et les fichiers Composer, `src/`, `config/`, `Images_Photos/`, les deux fichiers de tarifs de `data/`, les dépendances npm et les scripts qui construisent les pages ou le candidat (liste exacte dans `scripts/check_version.py` ; un test vérifie qu’elle couvre toutes les sources du candidat et tous les modules des générateurs de pages). La documentation, les tests et les suivis ne comptent pas. Le numéro ne baisse jamais.

Le contrôle est un test (`tests/test_version.py`) exécuté par la tâche `delivery-safety` de la CI : il compare au point de départ de la PR. En local : `python3 scripts/check_version.py origin/main`. Les workflows ne sont pas modifiés.

## Ce que porte la livraison

`prepare_delivery.py build` lit le numéro, l'inscrit dans `manifest.json` et le reçu de préparation, et ajoute au candidat `drupal/web/version.json` (application, numéro, date, commit court, libellé), au même format que les applications AVEREO. La vérification refuse un candidat dont ce fichier diffère du manifeste ou du commit. Les candidats antérieurs, sans numéro, restent vérifiables. La production promeut le ZIP qualifié tel quel : elle publie donc le même fichier.

Après une livraison, `https://tclongages.fr/version.json` donne le numéro installé. Le cockpit AVEREO pourra le relever avec le lecteur des versions installées, une fois celui-ci activé ; d'ici là il affiche l'état daté du dernier constat HTTP.
