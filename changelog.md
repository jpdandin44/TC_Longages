---
project: TC_Longages
document_type: changelog
title: Journal des évolutions du site
status: active
version: git
created: 2026-09-16
updated: 2026-12-21
owner: jpdandin
tags:
  - changelog
  - reprise
---

## 2026-12-21 — numéro de version 1.0.0

Le site a un numéro de version (`version.json`, départ 1.0.0) à augmenter à chaque PR qui modifie le site livré ; un test de la CI le contrôle. Le candidat de livraison le porte dans son manifeste, son reçu et un `version.json` publié. Aucun workflow modifié, aucune livraison. Voir [le guide](docs/numero-de-version.md).

## 2026-12-21 — sécurité Drupal 11.4.15

Verrous V2 et copie bêta de CI passés à Drupal 11.4.15 (SA-CORE-2026-020), Symfony 7.4.27, Guzzle, Twig, Composer Installers et lcobucci/jwt ; audits sans avis. Scaffold inchangé, aucun déploiement. Voir [le dossier de lancement](docs/lancement-beta.md#maintenance-des-dépendances--21-décembre-2026).

## 2026-11-27 — sécurité des dépendances de la candidate PR 37

Actualisation des verrous Drupal courant et bêta vers 11.4.14 et des
dépendances Symfony/Twig corrigées. Les sources bêta historiques sont
préservées. Correction du nom du paramètre attendu par Drupal dans les
formulaires de création et de suivi des cours (erreur HTTP 500), avec
vérification HTTP de leur ouverture et du parcours complet.
Voir [la reprise de recette](docs/point-session.md#reprise-des-contrôles-de-la-pr-37).

## Historique des envois et relance ciblée — 19 novembre

Destinataire conservé, anciennes tentatives visibles, relance limitée aux échecs/rejets et simulation sans transport en préproduction. Voir [le guide](docs/historique-relances.md). Production exclue.



## 2026-11-19 — chargement du formulaire de réponse

Ressources fixes incluses dans la page avec CSP par empreintes pour supprimer la dépendance aux requêtes statiques renvoyant 404 dans le profil du destinataire. Contrôles du rendu et des réponses ajoutés/conservés. Livraison préproduction uniquement.

## 2026-11-19 — messages de confirmation du Bureau

Les messages Drupal sont alignés avec le contenu du Bureau et ne passent plus sous le menu latéral fixe. Adaptation mobile conservée, styles limités au Bureau. Recette hébergée en cours dans le lot [Gmail](docs/gmail-communications.md).

## 2026-11-18 — dépendances Drupal corrigées

Verrous V2 et maintenance bêta de CI actualisés vers Drupal 11.4.13 pour les alertes SA-CORE-2026-017 et SA-CORE-2026-018 ; dépendance HTML5 mise à jour vers 2.12.0. Audits sans alerte. Snapshot bêta historique préservé. Aucun déploiement hébergé, mail ou signalement. [Périmètre et preuves](docs/lancement-beta.md#maintenance-des-dépendances--18-novembre-2026).

## 2026-11-18 — diagnostic du frontal et retour arrière

La capture hébergée révèle 19 redirections 307 signées Tiger Protect. L'essai same-origin n'a pas corrigé le blocage : retour arrière vérifié en préproduction, retrait du changement applicatif de la branche, PR32 conservée en brouillon. Les deux parcours hébergés restent non validés. Aucun courriel ni changement de production. [Diagnostic et prochaine action](docs/diagnostic-formulaires-locaux.md).

## 2026-11-18 — diagnostic local des soumissions

Ajout d'une recette HTTP isolée pour l'actualisation Contacts et la création/modification des brouillons : 20 contrôles réussis, rejoués avec Basic local, et vérification Chrome. Services Google simulés, envois interdits, base neuve. La boucle hébergée n'est pas reproduite ; aucun correctif applicatif ni déploiement annoncé. [Dossier et limites](docs/diagnostic-formulaires-locaux.md).

## 2026-11-17 — actualisation manuelle des contacts (préproduction)

Bouton « Mettre à jour les contacts », bilan daté des adresses distinctes, conservation du dernier succès en cas d’erreur. Lecture Google existante réutilisée, sans envoi et sans remplacement des destinataires fictifs de recette. [Recette vérifiée](docs/recette-v2.md#actualisation-manuelle-google-contacts--17-novembre-2026).

## 2026-10-25 — raccordement Google Calendar (en qualification)

Autorisation agenda séparée des Contacts, création d’un calendrier privé de recette et transmission des séries depuis le Bureau. Identifiants déterministes, contrôle de cible et des conflits, aucune invitation. Qualification réelle en attente du consentement Google.


## 2026-10-25 — agenda direct (préproduction)

Grille mensuelle privée sur Calendrier : ajout par jour, dates préremplies, modification des séries existantes, récurrences et exclusions affichées. Présentation mobile sur deux colonnes ; règles serveur conservées. Livré et vérifié en préproduction après six contrôles CI réussis ; données et Google inchangés. [Preuve](data/agenda-direct-verification.json).


## 2026-10-25 — Bureau V2 (préproduction)

Navigation en boutons, statut de communication séparé, personnalisation par canal en onglets horizontaux adaptatifs et contrôles de formulaire harmonisés. Recette HTTP locale : 23 contrôles réussis. Quatre fichiers livrés et vérifiés en préproduction après six contrôles CI réussis ; vues ordinateur et 390 pixels contrôlées, données métier inchangées. Production inchangée. [Preuve](data/bureau-ui-verification.json).

## 22 octobre — inscription depuis les communications

Liens d’inscription depuis les actualités et les courriels, miniature PDF/image dans le bandeau, suppression du bloc bas. Demande de lien par email avant réponse, bornée aux adresses de recette. Livré en préproduction après six CI réussies : parcours accueil/article/mail et miniature PDF vérifiés ; demande de lien remise selon cPanel, réception personnelle restant à confirmer. Voir le reçu d’inscription.


## 22 octobre — participations et canal courriel en préproduction

Ajout des réponses par occurrence, nombre de personnes, totaux, reconfirmation et fermeture ; ajout du canal courriel, aperçu et contrôle explicite des destinataires, lecteur Google Contacts configurable en lecture seule. Tests locaux sans envoi externe, six contrôles techniques CI réussis. Livraison ciblée de 14 fichiers, réponses et totaux vérifiés dans Chrome, aperçu du nouveau canal contrôlé sans envoi. Connexion Google réelle et campagne restent non réalisées. Voir [preuves](data/event-participation-mail-verification.json).


## 21 octobre — présentation du compte V2

Habillage commun des pages de connexion et choix du mot de passe ; action de confirmation explicite. Création du mot de passe Artemis confirmée par le responsable. Présentation livrée et vérifiée en préproduction uniquement ; six CI réussies.

## Réinitialisation de recette — 21 octobre 2026

Correction V2-MAIL-01 livrée uniquement en préproduction : transport password_reset limité à l’hôte et aux destinataires de recette existants. Essai Artemis accepté et réception confirmée par le responsable ; saisie personnelle du mot de passe à vérifier. [Workflow](workflows/reinitialisation-recette.md).

## Recette hébergée V2 — 21 octobre 2026

Campagne partiellement exécutée dans Chrome ; [résultats par parcours](docs/campagne-recette-v2.md). Données fictives uniquement, tarif brouillon restauré et série créée annulée. Réception des deux notifications confirmée par le responsable ; validations personnelles restantes. Nouveaux imports différés par choix du responsable, permissions Chrome inchangées. Aucun code livré ni production modifiée.

## Vue initiale du calendrier — 20 octobre 2026

Demande : Mois pour tous les visiteurs de préproduction à chaque ouverture, indépendamment des anciennes préférences. Semaine et Liste restent sélectionnables pendant la visite. Production exclue. Livré en préproduction le 20 octobre ; ancienne préférence Semaine ignorée et retour Mois après Liste/rechargement vérifiés.

## Agenda V2 — 20 octobre 2026

Agenda V2 livré en préproduction : suppression Ambiance, sept catégories avec couleurs et icônes, filtres, miniatures PDF/images liées aux communications. Vérifications : 29 HTTP, 19 métier et 3 JavaScript réussies. Premier paquet et correctif livrés : cache des scripts et sauvegarde après aperçu corrigés puis revérifiés en recette hébergée.


## 2026-10-19 — Événements de recette, préparation locale

Ajout du formulaire Bureau, liste des séries, récurrences, exclusions et annulation. Protection OAuth/CSRF, révisions concurrentes et isolement préproduction. 19 contrôles métier et 21 HTTP locaux réussis. Pas encore livré. [Guide](docs/evenements-bureau.md).

# Journal des évolutions

## 2026-10-19 — optimisations communications et agenda en préproduction

Copie du message validé avec repli manuel, aide au partage et affichage des supports. Vues Mois/Semaine/Liste, trois palettes mémorisées par navigateur et cartes des événements publiés. Tests locaux ajoutés au parcours de contrôle. Complément de neuf fichiers livré en préproduction et vérifié dans Chrome ; lecture des scripts, styles et logo rétablie par correction de trois dossiers publics. Aucune modification de production.


## 2026-10-19 — Lien d’adhésion depuis l’accueil de préproduction

Raccordement à la rubrique d’adhésion de l’accueil actuel, avec mention de recette fictive et conservation des contenus éditoriaux. Bouton vers le formulaire disponible seulement avec un catalogue publié. Treize contrôles locaux et parcours Chrome hébergé réussis ; fichier unique sauvegardé puis livré en préproduction, sans écriture en production.

## 2026-10-19 — Expéditeur de recette et réception du formulaire

Expéditeur de préproduction remplacé par la boîte existante du domaine dont SPF et DKIM sont valides ; sauvegarde privée et contrôles réalisés, sans modification de production ni DNS. Nouvelle notification du dossier fictif 3 reçue dans la boîte du club ; nouvelle invitation acceptée à l’envoi, réception encore à confirmer. Détails et preuves dans le [point de session](docs/point-session.md).

## 2026-10-19 — Finalisation locale des aperçus et tarifs

Aperçus PDF enregistrés et avant sauvegarde, reprise de l’affiche existante dans l’aperçu de saisie, retrait et remplacement par une image. Mise en page des tarifs vérifiée sur bureau/mobile. Correction de l’encodage des accents des courriels ; contrôle de leur contenu renforcé. Recettes HTTP adaptées aux liens Drupal préfixés `/fr/` sans affaiblir les contrôles d’accès. Nouveau préparateur de paquet V2 limité aux modules, sans Core ni configuration privée. Qualification et livraison suivies dans le point de session.


## Clôture du 18 octobre, enregistrée le 19 — complément local non livré

Corrections locales du tableau tarifaire sur bureau/mobile, aperçu des PDF enregistrés et aperçu du texte/support pendant la saisie. Ajout de PDF.js 6.4.299 embarqué. Vérifications visuelles locales réalisées ; régression complète et livraison encore à faire. Le test de courriel filtre les captures métier du module ; 20 contrôles réussis dans la restauration privée. Invitations/notifications préparées mais non installées, aucun courriel réel envoyé. [Reprise précise](docs/point-session.md).


## Complément V2 du 18 octobre — livré en préproduction

- Import d’affiche PDF existante, téléchargement protégé et conservation du fichier original.
- Choix des trois canaux, garde serveur de publication sur le site, partage manuel filtré.
- Update additive `11003` et recette HTTP dédiée ; PDF fourni essayé en brouillon local privé.
- Complément livré en préproduction, indépendamment du reçu historique catalogue/formulaire.


Livraison V2 du 18 octobre : paquet limité installé en préproduction protégée, catalogue en brouillon et recette navigateur en attente de connexion Bureau. Production exclue. Voir [la preuve](data/v2-preproduction-livraison.json) et [la reprise](docs/recette-v2.md).

## 2026-10-18 — Catalogue et formulaire de recette

Catalogue saisonnier éditable au Bureau, publication explicite, table d’accueil et formulaire communs, saisie fictive en deux étapes, récapitulatif et conservation du tarif au dépôt. Champs complémentaires de contact d’urgence et expérience dans la fiche Bureau. Aucune importation des fiches reçues. [Contrat](api/inscription-recette.md).


### Préproduction et libellé V2 — 18 octobre

Inventaire cPanel en lecture seule : Core 11.4.8 / OAuth 6.1.1 ; Flash News absent. Relevé et limites dans `docs/recette-v2.md`. Libellé V2 harmonisé « Cours Adultes compétition », 170 € inchangés. Aucun déploiement.


## 2026-10-18 — Reprise V2 isolée

Branche dédiée depuis main corrigé, sans Compétitions. Ajout du bandeau de dernière actualité publiée et test d’intégration Drupal avec retour transactionnel. Inventaire saisonnier et limites de recette documentés ; aucune livraison distante à ce stade.

## 2026-10-17 - Rapprochement de la PR #22 apres fusion de #23

- Integration de main dans la branche de preparation, en conservant le
  correctif tarifaire et l'orchestration des livraisons separement.
- Resolution documentaire et regeneration du manifeste ; aucune activation,
  fusion de PR ni livraison. Les confirmations precedentes ne qualifient pas
  automatiquement ce nouveau candidat pour la production.

## 2026-10-17 - Preparation de l'action manuelle de production

- Workflow manuel, catalogue desactive, controle de l'environnement protege,
  SSH verifie et controleur de transaction avec journal, sauvegarde restauree
  exigee, preservation de la maintenance et recuperation du code.
- Tests locaux sur fixtures, contrat du futur adaptateur o2switch, guide de
  revue et [note de version](docs/notes-de-version/action-production-manuelle.md).
- Aucun adaptateur heberge implemente ou installe par ce lot, aucune execution
  de production, fusion, modification des secrets ou de la preproduction.

## 2026-10-17 — Correctif tarifaire préparé, non déployé

- Cours Adultes à 150 €, cours adultes compétition à 170 € ; adhésion
  compétition maintenue à 100 €, autres tarifs inchangés.
- Source de correction distincte du relevé PDF historique, rendu officiel
  et delta limité pour l'accueil bêta, tests de préservation éditoriale.
- [Note de version et retour prévu](docs/correctif-tarifs-adultes.md).
  Administration des tarifs demandée pour V2, non implémentée dans ce lot.

## 2026-10-16 — Sources du candidat bêta corrigé

- Extraction immuable de 65 fichiers et contrat de correspondance avec le
  candidat qualifié ; 33 fichiers des modules comparés à l'historique bêta.
- Vérificateur, tests de bornage et job CI dédiés au verrou bêta.
- Verrou principal : cinq paquets du cœur Drupal passent à 11.4.10 ;
  dépendances et fonctions Bureau inchangées. Aucun remplacement hébergé.
- Guide de revue, reçu et socle documentaire actualisés ; contrôles de
  livraison et accords humains conservés comme prérequis distincts.

## 2026-10-13 — Reprise de la première saisie Admin

- Opération privée `initialise` ajoutée pour régénérer le lien natif sans
  reprovisionner le compte, le client ou les clés OAuth.
- Huit contrôles HTTP sur un compte fictif local : token de formulaire,
  première saisie, adresse dupliquée, persistance, connexion et protections.
- Opérateur corrigé installé avec sauvegarde privée et empreinte vérifiée ;
  nouveau fichier d'initialisation téléchargé, sans lecture du lien secret.
- À ce premier stade, saisie personnelle et recette OAuth réelle étaient
  encore attendues ; l'historique est conservé dans le reçu canonique.
- Second diagnostic : raccourci `/login` refusé lorsqu'une session Drupal
  existe déjà. Entrée native complète corrigée avec 18 contrôles réussis,
  dont sessions absente, identique et différente. PR #20 en brouillon et cinq
  contrôles techniques réussis sur un environnement neuf.
- Correctif installé avec sauvegarde privée restaurée et vérifiée ; fichier
  de remplacement remis sans lecture du lien. Mot de passe enregistré par
  le responsable, confirmé côté serveur, puis accueil Bureau déclaré visible
  et preuve OAuth présente pour le même compte.
- Création et modification du dossier fictif confirmées par le responsable,
  puis corroborées en base (révision 2). Ouverture de Communication et Gestion
  des comptes déclarée réussie. La revue humaine de phase reste distincte ;
  aucune publication, création de compte supplémentaire ou production autorisée.

## 2026-10-12 — Clôture et blocage de première initialisation

- Session close à la demande du responsable, sans validation de phase.
- Mot de passe Admin encore vide confirmé nativement ; compte/OAuth/Bureau
  installés, connexion réelle non qualifiée.
- Lien de première saisie incorrect : destination forcée retirant le token
  natif. Générateur corrigé localement, nouveau lien hébergé restant à tester
  et remettre ; adresse du club déjà utilisée, autre adresse à choisir.
- Reprise et limites consignées dans l'archive et le suivi canonique.

## 2026-10-12 — Bureau installé en préproduction et Admin initialisé

- Même paquet PR #19 installé après accord, Admin TC propre au club créé sans
  mot de passe ; clés/client/association et permissions métier vérifiés.
- Configuration privée raccordée, droits du répertoire Drupal restaurés à
  0555 après écriture atomique ; reprise sans recréer les identifiants.
- Trois sondes serveur et cinq sondes externes réussies pour la règle Basic
  bornée ; sept pages, contenus/révisions et transports V1 conservés.
- Fichier privé d'initialisation remis au responsable. La saisie personnelle
  du mot de passe et la recette OAuth réelle restent distinctes et attendues.

## 2026-10-12 — Préparation hébergée du Bureau après fusion de #19 (historique)

- Fusion vérifiée sans changement des 50 sources du paquet natif.
- Sauvegarde fraîche et restauration de fichiers/base comparées sur copie
  privée, dépendances Composer et droits/inscription fictive vérifiés.
- Opérateurs de promotion et initialisation du vrai Admin préparés ; compte
  sans mot de passe prévu, saisie personnelle dans Drupal, accès OAuth TC privé.
- Correction documentaire : Drupal est en 11.4.8, pas 11.4.6 ; aucune mise à jour
  du cœur n'est effectuée. Activation réelle et OAuth hébergé restent en attente.

## 2026-10-12 — Fournisseur OAuth propre au TC

- Simple OAuth 6.1.1 et dépendances verrouillées, Drupal inchangé.
- Fournisseur `tcl_identity` avec issuer TC, PKCE S256, nonce signé à usage
  unique et refus des clients externes/grants password, machine et refresh.
- Rôle **Admin TC Longages** pour Bureau, comptes et édition des pages ; premier
  compte de recette local, aucun compte ou clé réel créé sur l'hébergement.
- Recette du véritable fournisseur local ajoutée aux tests et à la PR #19 ;
  workflow dédié mis à jour pour les prérequis Composer, clés et Basic Auth.

## 2026-10-12 — Bureau avec accès OAuth

- Bouton **Bureau** inséré dans le menu des sept pages Drupal sans remplacement
  des modèles ou des textes édités ; page d'information `espace.html` conservée.
- Adaptateur TC OAuth/PKCE, identité signée et association explicite aux comptes
  locaux ; connexion native seule insuffisante pour les données Bureau.
- Dossiers natifs réutilisés ; gestion des comptes sans mot de passe métier,
  accès Capitaine limité et révocation des droits prise en compte.
- Fournisseur fictif et base locale isolée ; tests de jetons et de parcours,
  CI dédiée et vérification ordinateur/mobile. Le [reçu](data/bureau-oauth-verification.json)
  conserve les résultats exacts ; la connexion hébergée reste à qualifier.
- V1 confirmée par le responsable, sans retour bêta signalé ; aucune livraison
  Bureau, modification d'AVEREO ou ouverture de production dans cette réalisation.


## 2026-10-08 — Choix du moyen de contact

- Formulaire natif conservé en premier, avec explication du moyen de réponse.
- Liens Gmail et messagerie habituelle ajoutés au contact Drupal.
- Actions de contact de l'accueil et des autres pages raccordées à ce choix.
- Liens externes limités au destinataire public ; aucun texte du formulaire
  transféré et aucun compte Google connecté par le site.
- Ajustements locaux et PR #18 ; le reçu `contactMailChoices` du
  [suivi technique](data/framework-revue-verification.json) distingue ce candidat
  de la version précédemment installée en préproduction.

## 2026-10-07 — Commandes d’édition et contact du club

- Commande **Modifier cette page** reliée aux sept contenus Drupal et à leurs
  droits existants ; visiteurs et comptes en lecture sans commande d'édition.
- Contact natif vers `tclongages@gmail.com`, destinataire fixe, protections et
  refus explicites ; signalement conservé séparément.
- 76 contrôles HTTP du contact/édition réussis en capture, enregistrement
  éditorial natif vérifié et valeurs initiales rétablies en local.
- [Workflow](workflows/edition-contact-preproduction.md) et
  [reçu](data/edition-contact-verification.json) créés ; livraison hébergée
  et réception Gmail encore à qualifier.

## 2026-10-07 — Vue Mois et rapprochement de la PR #17

- Calendrier local et composant officiel réglés sur Mois.
- Construction explicite des modèles Drupal pour la seule préproduction
  protégée, avec contrôle du manifeste et de l'unique iframe.
- Onze conflits documentaires et de suivi rapprochés après fusion de #16 dans
  `main` ; les apports antérieurs restent conservés dans la même PR #17.
- Préparation du passage hébergé demandé ; installation et recette non
  déclarées réussies par les seuls contrôles locaux.


## 2026-10-07 — PR agenda réunie avec main

- Conflits de la PR #17 résolus après fusion de #15, en conservant le composant
  agenda officiel et l’aperçu local distinct, la nouvelle photo et l’éditeur Drupal.
- Priorité au site ; dépôt séparé du cockpit envisagé et reporté par le responsable.
- Preuves de recette et documentation requalifiées sur le candidat réuni.

La demande complémentaire du 7 octobre remplace la photo d’accueil par
[Image_terrain_OK.png](Images_Photos/Image_terrain_OK.png), fournie dans le dossier de la photo originale.
Le PNG de 1448 × 1086 pixels est intégré sans modification ; l’original JPEG
reste conservé. Les contrôles d’empreinte des pages sont adaptés à cette source.


## 2026-10-07 — Agenda partagé en aperçu local

- Iframe Google sur Calendrier, vue en liste en français et fuseau Paris.
- Largeur adaptative, titre accessible et lien d’ouverture indépendant du compte connecté.
- Construction et serveur dédiés au port 4184 ; configuration officielle conservée.
- Contrôles de ressource, restriction du cadre à Google et manifeste réservé à l’aperçu local.
- [Guide](api/google-calendar.md) et [reçu](data/agenda-local-verification.json) du lot.
- Préparation d’une PR dédiée depuis la branche de #15 pour isoler le diff,
  candidat Git et projection dérivée du seul lot agenda dans le suivi de branche.
- Régression révélée par la CI sur la nouvelle photo : extraction du contenu
  principal de l’éditeur Drupal adaptée aux grandes images intégrées, avec
  contrôle de la vraie page et conservation des octets au rendu.


## 2026-10-07 — Recette locale et réalignement de la PR #16

- Réunion de la branche cockpit avec `main` après la fusion de #15 ; quatre
  conflits documentaires et de manifeste résolus en conservant les deux apports.
- Recette locale 4181 relancée dans une copie isolée ; sources opérationnelles,
  données, brouillons et observations non commises conservés.
- Sources candidates déclarées séparément du suivi opérationnel ; contrôle natif
  et garde de fusion conservés, tests de séparation des lectures/écritures.
- Guide clarifiant le cockpit, l’édition Drupal et leurs environnements distincts.
- Aucun merge de #16, déploiement ni nouvelle confirmation humaine.

## 2026-10-06 — Cockpit des versions et périmètre partenaires

- Lecture des itérations canoniques de checkouts déclarés ; accueil par version,
  changements, PR, liens du site et résultats de contrôle.
- Revue, Valider et Demander des corrections avec critères, commentaire,
  confirmation, vérification du candidat et nouvelle lecture GitHub à la validation.
- Conservation des événements historiques, sauvegardes avant écriture et
  invalidation des validations dépendantes après correction/changement de candidat.
- Brouillons de critères/commentaires conservés dans la session de l'onglet ;
  aucune confirmation réutilisée après rechargement ou changement du dossier.
- Exigence de bannière partenaires V1.1 ajoutée ; réalisation et assets attendus.
- Aucun déclenchement de workflow, merge ou déploiement par ces boutons.

## 2026-10-07 — Résolution des conflits de la PR #15

- Réunion de `main` après la fusion de #14 dans la branche du correctif V1.
- Contenus documentaires et itérations support/V2 conservés ; décisions
  historiques inchangées et sorties dérivées régénérées.
- Recettes CI support et MariaDB conservées ensemble, avec contrat de test
  et empreinte du workflow réalignés.
- Nouveau candidat Git et preuves séparés du candidat déjà installé en
  préproduction. Les travaux locaux de bêta-test restent préservés.

## 2026-10-06 — Simplification du formulaire de signalement

- Quatre éléments visibles : type, description, e-mail facultatif et
  confirmation obligatoire de la transmission au club.
- Retrait de la saisie d'objet et de l'affichage de la page concernée ;
  objet déterminé par le serveur, page d'origine conservée automatiquement.
- Demandes existantes et suivi privé conservés, sans migration de stockage.
- Recette ciblée de l'enregistrement sans objet ni e-mail et des protections ;
  candidat et installation privée de préproduction attestés par le reçu.

## 2026-10-06 — Édition native des textes et préparation de préproduction

- Réutilisation de l'éditeur préparé, complétée pour rubriques, questions et
  légendes ; contenus natifs, révisions et rendu des textes sans HTML libre.
- Légende « photo fournie par le club » vérifiée sur la page locale et éditable.
- Recette HTTP d'enregistrement, affichage, échappement et restauration exacte.
- Paquet additionnel, outils de sauvegarde/restauration isolée et installation
  limitée à la préproduction, sans nouvelles ressources SQL ni écriture de production.
- Collecteur de test explicitement exclu de la qualification du transport réel.

## 2026-10-06 — Correctif V1 de signalement, en recette locale

- Bouton sur les sept réponses de pages Drupal ; formulaire proposé de
  problème/besoin avec confirmation et page d'origine sans paramètres.
- Stockage privé durable, suivi paginé par état, responsable, notes et
  historique ; protection des conflits et des doubles soumissions.
- Courriel capturé en développement, échecs conservés dans le suivi et
  transport hébergé fermé par défaut ; réception réelle non attestée.
- Boîte `support@tclongages.fr` créée personnellement et présence confirmée
  dans cPanel, sans modification des DNS ou redirections.
- Runtime et session locaux séparés de la V2, nouvelle recette automatisée
  du support dans un checkout CI jetable. Aucun déploiement du correctif.
- Référence de stratégie manquante consignée, sans créer un faux document.

## 2026-10-06 — Reprise locale et qualification de la mise à jour Bureau

- Correction du débordement des formulaires sur téléphone ; neuf observations
  Bureau à 390/1 280 pixels, libellés et champs obligatoires conservés.
- Fixture MariaDB autonome et isolée : 26 contrôles de l'installation additive,
  de l'update native, des révisions et des images ; dossiers/comptes préservés.
- Sauvegarde restaurée dans une deuxième base fictive : 39 tables, schémas et
  toutes les lignes comparés, valeurs binaires comprises.
- Job CI natif PHP 8.3/MariaDB et syntaxe PHP élargie aux helpers/tests ; résultats
  GitHub à vérifier sur le nouveau candidat. Recettes locales et clôture conservées.
- Contrat des tests CI actualisé pour le job MariaDB et l'action PHP épinglée,
  après constat GitHub de l'ancienne liste de jobs ; droits de lecture conservés.
- Agenda public confirmé non créé : affichage désactivé, ID attendu.
- Aucune livraison hébergée ni validation humaine créée par cette reprise.

## 2026-10-05 — Communication du Bureau intégrée en V2 locale

- Brouillons, copie d'affiche et révisions conservés en base Drupal.
- Quatre aperçus et confirmations séparées de validation/publication ; modification
  retirant la publication, anciennes révisions et URL privées contrôlées.
- Actualités publiées dans l'accueil et les pages publiques de la V2 locale.
- Liens et partage manuel WhatsApp, Facebook, ADOC et Ten'Up, limite ADOC,
  retrait du site et archives restaurables.
- Update additive, recette HTTP, guide et suivi V2 ; aucun déploiement.

## 2026-10-05 — Première réalisation locale V2 des comptes et du Bureau

- Module Drupal centré sur la saisie Bureau des nouveaux adhérents Adultes/Mineurs,
  recherche, coordonnées, responsable légal et suivi du dossier.
- Gestion des équipes différée et désactivée par configuration ; comptes natifs
  Bureau/Capitaine conservés, sans accès des capitaines aux dossiers d'adhésion.
- Formulaires de création/modification, blocage et remplacement de mot de passe,
  droits serveur, CSRF et refus d'une ancienne fiche.
- Base SQLite et fixtures locales séparées ; recette HTTP des inscriptions,
  doublons, révisions, comptes et refus d'accès conservée dans le reçu du lot.
- Itération canonique distincte, guide de recette et reçu technique.
  Aucun déploiement V2 ni changement de données de production.
- Ten’Up public et ADOC consultés en lecture : relevé de compétition disponible,
  session ADOC expirée, aucune API ou synchronisation qualifiée.
- Composant de calendrier intégré préparé en français, horaires Paris ; activation
  conditionnée au partage de l'agenda public dédié choisi par le responsable.
  L'agenda principal fourni refuse l'accès public ; son partage est inchangé.

## 2026-10-05 — V1 officielle publiée

- Accord explicite de production consigné ; même ZIP `14c270431af12397…` issu
  de `49b4ef7` raccordé au domaine officiel, puis ouvert à 18:14 UTC.
- Sept pages contrôlées en visite anonyme, français, HTTPS et `www` vérifiés ;
  préproduction toujours sous maintenance, courriels automatiques neutralisés.
- Retour réel à l'ancienne racine éprouvé sur les deux noms, sauvegardes privées
  et base de production distincte conservées.
- Configuration Apache de production identifiée et vérifiée : redirection HTTPS,
  refus 403 des fichiers privés, indexation des seules réponses publiques 200.
- Note de livraison et preuves opérationnelles rattachées au suivi canonique ;
  critères, commentaires et validations humaines préservés.
- Comptes et permissions par équipe conservés pour V2 ; aucune automatisation
  de mise à jour d'une production existante déclarée opérationnelle.

## 2026-10-05 — Revue simplifiée et PR candidate obligatoire

- Trois décisions : Revue, Valider et Demander des corrections ; retrait du
  démarrage et de l’autorisation de suite, progression locale après validation.
- Validation refusée côté serveur tant que la PR candidate n’est pas fusionnée
  et rattachée au candidat exact ; GitHub revérifié sans cache lors de l’accord.
- États candidats affichés depuis le même contrôle que le bouton ; conservation
  des critères, commentaires et validations historiques sans approbation créée.
- Correction dans une nouvelle PR après la fusion humaine de la PR #12 ; aucune
  intervention sur le site hébergé. Exigences du futur cockpit et des notes de
  version consignées pour l’itération suivant la livraison V1.

## 2026-10-05 — V1 publique et préparation fiable des versions

- Périmètre V1 recentré par le responsable sur le site public ; comptes et
  droits par équipe conservés pour V2.
- Candidat Drupal installé revérifié contre le reçu GitHub : 26 687 fichiers,
  empreintes ZIP et manifeste cohérentes, aucune reconstruction.
- Refus d'écraser un paquet existant, publication après vérification complète
  et contrôle du reçu contre les octets du candidat ajoutés au constructeur.
- Garde-fous de livraison et d'installation ajoutés à la CI Linux des PR,
  avec contrôle de syntaxe PHP propre au site ; archivage précédé du contrôle
  du reçu dans la préparation manuelle.
- Sauvegarde privée hébergée réussie, SQL et fichiers intégralement relus ;
  26 819 fichiers restaurés et vérifiés dans une nouvelle copie privée.
- Après accord `TCL-PROD-PREP-20261005`, certificat gratuit officiel émis et
  reconnu sur le domaine et `www`, base de production dédiée créée et même
  ZIP préparé hors domaine dans une nouvelle racine propriétaire.
- Utilisateur SQL de production créé personnellement ; dix droits appliqués
  sur sa seule base après accord `TCL-PROD-SQL-20261005`, encodage Unicode
  corrigé avant import. Saisie privée contrôlée avec succès, puis restauration
  des 43 tables et démarrage des copies restaurée et de production vérifiés.
  Français, maintenance, non-indexation et courriels neutralisés confirmés.
  Ancienne racine et copie de retour comparées à la sauvegarde : concordance.
  Permissions Apache, routage HTTP et retour arrière réel restent à qualifier.
- [PR #11](https://github.com/jpdandin44/TC_Longages/pull/11) fusionnée par le
  responsable sur `1aa1581` ; quatre confirmations de revue cochées dans GitHub.
  CI technique et livraison réussies avant et après merge ; arbre fusionné
  identique au candidat qualifié. Aucune bascule ou ouverture exécutée.
- Dossiers de Cadrage et Préproduction réalignés sur la V1 publique ; les
  fonctionnalités Bureau/Capitaine et l'édition restent en V2. Requalification
  locale du dossier de revue après les mises à jour documentaires, sans
  modifier les critères obligatoires ou les décisions humaines.
- Validation locale en un clic : critères, commentaire et confirmation
  personnelle restent obligatoires ; leur enregistrement et la décision
  sont atomiques. L'autorisation de la phase locale suivante la passe en
  cours ; le bouton de démarrage séparé est retiré, l'historique conservé.

## 2026-10-04 — Clôture demandée, objectif de production non atteint

- Travail mis en pause à la demande du responsable ; état réel et reprise
  documentés dans le point de session, avec blocages et travaux locaux conservés.
- Brouillons privés sauvegardés, serveur du suivi arrêté, cPanel déconnecté
  et onglets d’hébergement fermés. Préproduction conservée sous maintenance.
- Correction locale du suivi et installation SQLite de l’éditeur conservées ;
  aucune nouvelle PR publiée, validation humaine, bascule ou ouverture créée.

## 2026-10-04 — Validation directe des phases locales

- Correction du bouton grisé alors que tous les critères sont cochés : la
  validation personnelle enregistre ensemble les critères et la décision,
  sans imposer une sauvegarde préalable séparée des cases.
- Commentaire, confirmation personnelle, dossier remis, version et preuves
  recevables restent requis. Une revue partielle peut toujours être conservée.
- Reprise des brouillons de plusieurs phases avec les libellés inchangés et
  confirmation remise à zéro ; aucun accord humain généré par la correction.

## 2026-10-04 — Recette centrée sur le site et administration française

- Accueil du site hébergé ouvert dans la session administrateur personnelle ;
  sept pages parcourues, titres présents et aucun débordement horizontal au
  format observé. Aucun formulaire public envoyé.
- Lien de recette de la PR #9 et modèle des futures PR orientés vers le site
  de préproduction ; quatre libellés obligatoires et coches conservés.
- Modules natifs de langue et traduction activés avec la dépendance File ;
  français par défaut et 10 480 traductions importées (99,92 %).
- Réglages de maintenance en français, case toujours cochée ; contrôle HTTPS
  anonyme après réglage : accueil 503 non indexable, connexion française 200
  non indexable. Comptes métier, édition et retour arrière restent à qualifier.

## 2026-10-04 — Drupal installé en préproduction

- Mot de passe SQL et fichier privé synchronisés personnellement ; connexion
  applicative réussie et base vide constatée avant installation.
- Qualification réelle rafraîchie : DNS, HTTPS reconnu, PHP HTTP 8.3.33,
  18 extensions et huit chemins fermés ; sonde déplacée en privé.
- Même ZIP `49b4ef7` installé sur MariaDB 11.4.13. Maintenance, courriels
  neutralisés, inscription réservée à l’administration et cron arrêté relus
  par un processus neuf ; connexion native disponible en HTTPS.
- Dix-neuf chemins HTTPS contrôlés anonymement, dont neuf routes publiques
  en 503 non indexables. Aucune recette connectée ni ouverture de production.

## 2026-10-04 — Reprise de revue et diagnostic SQL

- Correction locale du blocage empêchant de reprendre une validation devenue
  historique : action humaine disponible, décision précédente conservée,
  dépendance nommée et nouvelle approbation toujours requise.
- Enregistrement des critères présenté comme action principale ; simple note
  explicitement distincte. Libellés des checklists conservés.
- Nouvelle vérification SQL : refus 1045 ; fichier privé toujours enregistré
  à 17:22:27 UTC malgré le changement signalé. Éditeur simple rendu modifiable
  et rattachement utilisateur/base relu dans cPanel, sans lecture des secrets.
- Installation distante toujours en attente ; aucun changement de production.

## 2026-10-04 — Périmètre de recette des comptes rendu explicite

- Rattachement des PR d’environnement et d’installation préparé dans la phase
  Préproduction ; critère obligatoire conservé sans approbation automatique.
- Dossier de recette précisé : droits SQL, administrateur Drupal prévu,
  rôles Bureau/Capitaine et édition des pages encore absents du paquet V1.
- Tests attendus et périmètre supplémentaire à confirmer consignés. Une PR
  de configuration ne devient pas une preuve d’édition fonctionnelle.

## 2026-10-04 — Configuration principale terminée et garde d’installation adaptée

- Accord distinct reçu après fusion humaine de la PR #7 ; lot principal appliqué.
- PHP partagé 8.3, racine dédiée fermée, préproduction/DNS public, certificat
  reconnu, base vide UTF-8/InnoDB et dix droits SQL relus. Mot de passe soumis
  personnellement ; page d’attente officielle inchangée et Lune conservée.
- Sonde sans secret : PHP HTTP 8.3.33, 18 extensions, GET/HEAD, refus POST,
  chemins privés fermés ; refus Apache restauré puis sondes déplacées en privé.
- Adaptateur lié au compte principal et aux sept champs d’identité du reçu ;
  quatorze tests Linux de frontières réussis, sans exécution Drupal distante.
- Limites : résolveur Windows ordinaire, PDO applicatif, première installation,
  recette et retour arrière à qualifier ; aucun Drupal transféré ou ouvert.

## 2026-10-04 — Inventaire principal et lot de configuration préparé

- Connexion personnelle au compte TC principal relue ; PHP 8.1 partagé,
  PHP 8.3 disponible, trois extensions obligatoires manquantes et zéro base/utilisateur SQL.
- Page d’attente actuelle sans code PHP, comparée à la sauvegarde ; export
  de fichiers du 4 octobre restauré en copie privée : 69 fichiers et deux liens.
- Formulaire de préproduction préparé sans soumission ; lot PHP, racine fermée,
  DNS/HTTPS et SQL dédié présenté dans le plan. Ressources de la lune conservées.
- Aucun réglage appliqué, nouveau mot de passe saisi par l’agent, transfert
  Drupal, installation, livraison ou ouverture. Recette et restauration applicatives restent à faire.

## 2026-10-04 — Choix du compte principal confirmé

- Le responsable retient l'organisation AVEREO pour la préproduction TC :
  dossier et base propres dans le compte principal du domaine.
- Choix consigné avec sa portée, sans accord de configuration déduit ;
  reconnexion personnelle et inventaire requis avant le lot correspondant.
- Champ d'identifiant cPanel corrigé ; mot de passe et connexion non soumis par
  l'agent. Sources et suivi réalignés, ressources de la lune conservées.

## 2026-10-04 — Correction du plan d'hébergement

- Comparaison AVEREO/TC établie : même compte pour le domaine et la préproduction
  AVEREO, lune distincte pour la préparation TC ; limites des lectures indiquées.
- Proposition technique en `universe.wf` retirée après vérification de son
  exclusion de l'émission Let's Encrypt o2switch ; ancienne demande d'accord
  devenue sans objet, sans création de domaine.
- [Plan de déblocage](docs/preparer-lune-tc.md), prochaine action et exigences
  corrigés ; compte principal recommandé à qualifier, choix humain non acquis.
  Code, ZIP et ressources d'hébergement conservés ; aucun transfert exécuté.

## 2026-10-04 — Reprise et première installation préparée

- Connexion cPanel et accès au terminal existant vérifiés ; PHP CLI 8.3.33,
  `pdo_mysql` et Python 3.6.8 observés. Formulaire de l'adresse temporaire
  préparé, sans soumission ni accord reçu.
- Adaptateur local : même ZIP, extraction privée vérifiée, refus d'une cible
  contenant des données, installation sans arguments secrets, contrôle neuf de
  la maintenance. Aucune suppression SQL automatique ni ouverture implémentée.
- Revue Claude obtenue avec Sonnet 5.5 Moyen, un échange ; tests de frontières
  réussis sur Linux, procédure et suivi actualisés. Installation MySQL/Drupal
  hébergée, recette, restauration et livraison demeurent à qualifier.

## 2026-10-03 — Clôture avec blocages et reprise conservée

- Session arrêtée à la demande du responsable ; adresse temporaire non soumise, accès cPanel déconnectés, sept onglets fermés et aucun service sur les cinq ports locaux du projet.
- Acquis PHP/SQL et sauvegardes conservés ; ordre de reprise documenté : cible, DNS/HTTPS/runtime, première installation, recette et retour arrière, puis production autorisée.
- Phase 1 et validations humaines préservées ; aucune installation Drupal ni ouverture publique déduite de la clôture.

## 3 octobre — préparation isolée partielle

PHP 8.3 appliqué dans la lune ; dossier créé et règle Apache fermée déposée puis relue ; base vide UTF-8 et utilisateur SQL personnel avec dix droits dédiés enregistrés. Refus du rattachement de préproduction consigné, avec adresse temporaire proposée et contrôles DNS/HTTPS/runtime encore ouverts. Le domaine officiel n’a pas été déplacé. Voir le [reçu](data/activation-lune-verification.json).

## 2026-10-03 — Préparation fusionnée et compte de préproduction actif

- Fusion de la PR #5 constatée ; première construction Linux par l'Action manuelle réussie sur le commit de fusion, ZIP reçu vérifié intégralement sur le poste.
- Lien de validation de la PR corrigé vers l'aperçu local des sept pages ; libellés obligatoires et coches humaines conservés par l'agent.
- Trois exports récents du compte et archive fraîche de la racine publique restaurés en copie privée, avec intégrité et empreintes vérifiées ; aucun réimport sur le compte actif.
- Première lune gratuite activée personnellement, compteur 1 active / 7 restantes et accès séparé confirmés. Configuration et recette hébergée restent à réaliser.
- Protocole GitHub et cockpit raccordé au suivi canonique ; décisions et validations historiques conservées. Point de reprise et liens documentaires actualisés.

## 2026-10-01 — Clôture de journée et reprise conservée

- Arrêt demandé par le responsable ; formulaire d'activation annulé sans soumission, déconnexion cPanel confirmée et onglet fermé.
- Point de reprise et reçus alignés sur la clôture ; sauvegardes privées et changements locaux préservés. Aucun service observé sur les cinq ports locaux du projet.
- PR #5 relue en brouillon, CI technique réussie sur le dernier commit distant ; documents locaux à figer avant nouvelle remise. Aucun commit, push, merge, activation ou déploiement lors de la clôture.

## 2026-10-01 — Sauvegarde vérifiée avant activation de la lune

- Accord humain borné enregistré pour sauvegarde, restauration privée et première activation gratuite.
- Trois archives du compte restaurées dans une copie privée : 75 fichiers et deux liens vérifiés ; archive fraîche de toute la racine publique restaurée et comparée à l'instantané.
- Zéro base et zéro utilisateur SQL confirmés dans cPanel. Aucun réimport du compte actif ; réinstallation DNS/certificats et modes POSIX non testés.
- Activation arrêtée devant la demande de nouveau mot de passe, pour saisie et soumission personnelles. Reçu expurgé et point de reprise actualisés ; aucun site installé ou ouvert.

## 2026-10-01 — Préparation GitHub issue de la chaîne Drupal AVEREO

- Nouvelle Action manuelle de préparation sur commit examiné : construction sans secrets ou qualification SSH seule, dans un environnement TC distinct.
- SSH strict, contrôle des archives et provenance paramétrés ; tests hostiles et pannes d'accès, nettoyage des clés. Construction ZIP portable avec manifeste exhaustif.
- Source AVEREO figée et revue Claude Sonnet Moyen documentées ; aucun fichier du site AVEREO actif modifié, aucun accès ou déploiement TC effectué.
- Documentation et suivi de reprise actualisés ; première installation, sauvegarde restaurable et recette hébergée restent ouvertes.

## 2026-09-30 — Reprise avec Claude et qualification PHP préparée

- Revue ciblée obtenue via le connecteur Computer Use ; prompt de référence conservé, recommandations confrontées au code et aux sources officielles.
- Sonde PHP dérivée du verrou Composer, générée localement et fermée par défaut ; diagnostics sans secret, méthodes GET/HEAD et refus de POST.
- Lectures DNS et GitHub reprises ; préparation du test distant et retour à la fermeture documentés. Aucun sous-domaine, certificat, base ou site distant créé ou ouvert.
- Résultats locaux et limites consignés dans le reçu de reprise ; modifications de la session précédente préservées.

## 2026-09-29 — Cible de préproduction isolée retenue

- Le responsable retient un sous-compte o2switch dédié au club pour préparer `preprod.tclongages.fr`, sans basculer le PHP commun aux autres domaines.
- Les deux options et les risques de migration ultérieure du domaine principal sont documentés ; aucun sous-compte, domaine, certificat ou site distant n'a été créé.

## 2026-09-29 — Parcours de livraison V1 simplifié, candidat Drupal préparé

- Parcours de quatre étapes décrit dans un registre JSON et un guide ; interface historique conservée sans nouvelle page de suivi.
- Génération locale des sept pages publiques Drupal à partir de la V1, avec manifeste SHA-256 et refus de source inattendue.
- Indexation toujours refusée par défaut ; retrait limité aux réponses publiques autorisées avec drapeau explicite. Modèle hébergé différenciant préproduction et production.
- Aucune installation, modification DNS/HTTPS ni ouverture distante exécutée.

## 2026-09-29 — PR propres à chaque phase dans le suivi local

- La phase 0 référence explicitement les PR #1, #2 et #3 ; les autres phases n’affichent aucune PR non rattachée.
- L’interface présente la liste avant les dossiers, lit les états publics GitHub avec cache et signale une lecture indisponible. Aucun état de PR ne valide une phase.

## 2026-09-29 — Ouverture du suivi depuis une PR

- Correction du refus d’un clic externe vers l’accueil local ; contrôles d’origine, de jeton et des routes privées conservés.
- Régression HTTP couvrant la navigation autorisée et les lectures, écritures et incorporations externes refusées.
- Fusion humaine de la PR initiale constatée ; aucun déploiement ni accord de phase déduit de cette fusion.

## 2026-09-29 — Revue utilisable et raccordement des PR

- Interface : accès direct à la revue, motifs précis des boutons indisponibles, commentaire conservé après enregistrement des critères.
- Raccordement Git conservant le commit initial, préparation du premier lot public et séparation des détails internes de l’hébergement.
- CI Windows reproductible avec les PDF vierges fournis, contrôles technique et de checklist, sans livraison automatique.
- Revue liée à un commit source et un manifeste ; les résultats courants et la référence PR sont consignés dans le registre et son reçu, séparément des décisions humaines.

## 2026-09-29 — Suivi interactif et socle Drupal dédié

- Interface locale sur 4181 : notes persistantes, critères, états des commentaires, revue et décisions distinctes ; révisions, sauvegardes et gardes de requêtes.
- Exception d'installation tracée avec échéance et critères de réactivation, sans autorisation de production.
- Drupal dédié local sur 4182 avec maintenance native ; sept pages V1 servies par le module `tcl_site`, dépendances Composer verrouillées et état privé hors racine publique.
- Dépôt privé et branche `main` lus via le connecteur GitHub ; compte cPanel inspecté, sans déploiement. Les refus CLI antérieurs ne s'appliquent pas au connecteur.
- Guides d'installation, sources structurées et documents courants réalignés. Les résultats finaux et réserves figurent dans [le point de session](docs/point-session.md) ; les entrées ci-dessous conservent l'historique des lots précédents.

## 2026-09-29 — Reprise et framework de développement piloté

- Référence du framework reçue conservée avec ses empreintes ; profil du club et suivi des huit phases adaptés à l'état V1, sans validation historique importée.
- Adaptateur local en lecture seule, génération des tableaux Markdown/HTML et gardes testées ; aucune commande d'approbation, connexion serveur ou livraison.
- Modèles de PR et vérificateur associés, patrons d'Actions inactifs, exclusions Git et conservation des octets sources préparés pour le dépôt communiqué.
- Documentation de reprise et de préparation du dépôt ajoutée ; accès GitHub refusé et dépendance aux PDF tarifaires hors dossier explicités.
- Domaine marqué `obtained-user-confirmed` dans la configuration, sans qualification DNS/HTTPS ni activation Drupal/Google. Les archives de démonstration sont conservées.

Les vérifications et leurs limites sont consignées dans le [point de session](docs/point-session.md). Cette entrée d’adoption précédait le raccordement Git décrit ci-dessus ; aucun déploiement du site n’a été effectué.


## 2026-09-24 — Paquet V1 pour présentation sur le sous-domaine

- Ajout d'une variante `officiel-demo-o2switch/` et du ZIP `tc-longages-v1-demo-o2switch.zip` pour le dépôt manuel de la nouvelle V1, distincts de la revue locale et de la démo historique.
- Sept pages officielles autonomes, `robots.txt`, `.htaccess` et `maintenance.active` ; ouverture seulement avec `maintenance.inactive` seul, fermeture par défaut y compris si les deux témoins existent ou manquent. À l'ouverture, les anciennes routes sont refusées même si des fichiers ont subsisté.
- Création du [guide de dépôt V1](docs/publier-v1-sous-domaine.md) : bonne racine, sauvegarde et extraction privées, 503 constaté avant copie, contrôles des routes, fermeture et retour arrière complet. La [recette du paquet](docs/recette-v1-sous-domaine.md) distingue les preuves locales et les vérifications distantes restantes.
- Orientation Drupal pour l'authentification sur `tclongages.fr`, installation dédiée ou raccordement existant « À déterminer ensemble » ; demande de réutilisation de la logique CONNECT à qualifier. Aucun module, fournisseur ou rôle réel activé dans le paquet statique.
- README, architecture, exigences, feuille de route, décisions, consignes et guides d'intégration/authentification alignés avec cette distinction.

Aucun dépôt sur l'hébergement, changement DNS/HTTPS, connexion Google ou installation Drupal réalisé par l'agent. Contact demeure un aperçu sans envoi ; le support de test reste prévu et non activé. Le paquet `tc-longages-officiel-apercu.zip` conserve son refus Apache inconditionnel.

## 2026-09-24 — Contact Google commun et support de test prévu

- Contact public remplacé par **`tclongages@gmail.com`** dans les sources courantes, les variantes régénérées et les instructions opérationnelles ; `club.email` devient la source unique, injectée par le générateur partagé. Le compte Google de référence conserve la même adresse.
- Adresse supplémentaire **`support@tclongages.fr`** préparée en statut `planned`, affichée sur Contact comme non activée, sans lien d'envoi. Les demandes restent orientées vers l'adresse principale.
- Statut d'authentification clarifié : aucun raccordement Drupal dans la V1 ; client OIDC générique expérimental antérieur conservé, inactif, sans rôle Capitaine ni fournisseur réel configuré.
- Documents courants alignés et quatre ZIP actifs régénérés : aperçu officiel, visite prototype, démonstration o2switch et vitrine seule. Les pièces fournies, baselines et preuves historiques sont conservées avec leur rôle distinct. La [recette officielle](docs/recette-officiel.md) consigne les contrôles de cette révision.

Aucune boîte ou alias créé, aucune redirection, connexion Google, automatisation d'agent, modification DNS/HTTPS ou publication réalisée. L'activation du support et le choix d'authentification restent des opérations distinctes à préparer et décider.

## 2026-09-24 — Numéro de rue confirmé

- Prise en compte du numéro communiqué par l'utilisateur : **35, chemin de Muret, 31410 Longages**.
- Adresse commune et configuration officielle actualisées pour aligner l'affichage, les coordonnées structurées et le lien d'itinéraire. L'aperçu officiel et son archive de revue sont régénérés localement.
- Les contrôles de cette correction sont distingués de la recette initiale à 87 tests dans l'[addendum de recette](docs/recette-officiel.md#révision-du-24-septembre--numéro-de-rue-confirmé). Les pièces reçues, la baseline et les anciennes archives restent préservées ; aucune publication ni modification d'hébergement.

## 2026-09-24 — Intégration du cadrage officiel V1

- Lecture complète de la spécification et des neuf feuilles des deux classeurs, sans modification des pièces reçues ; 30 décisions finales concordantes, 52 tâches et 25 scénarios de recette identifiés.
- Priorité au P0 vitrine/équipes/calendrier/disponibilités ; inscription complète, paiement et automatisations exclus. Conservation séparée des démonstrations d'inscriptions et de communication existantes.
- Confirmation du futur domaine `tclongages.fr` et du compte Google de référence `tclongages@gmail.com` ; adresse publique `23310230@fft.fr` alors conservée (choix remplacé par la révision de contact ci-dessus), aucune URL Google inventée ni connexion activée.
- Baseline locale de 182 fichiers avant intégration, avec manifeste et empreinte ; aucune sauvegarde distante ni création de dépôt Git annoncée.
- Génération d'une variante officielle autonome en sept pages, d'une configuration centrale et d'un aperçu local distinct. G0 réalisé localement et G1 qualifié pour l'identité et la navigation ; contact G2 simulé. Aucun accès interne V1, envoi de contact ou service Google opérationnel revendiqué.
- Documentation structurante alignée et création du [suivi d'intégration officiel](docs/integration-officiel.md), avec écarts des sources, critères G0 à G8 et décision d'authentification requise avant G3.
- Archivage de revue à dix fichiers, avec refus Apache 503 inconditionnel ; aucune ouverture possible par renommage du témoin. [Provenance des pièces reçues](data/officiel-sources.json) et manifestes conservés séparément.

La [recette officielle](docs/recette-officiel.md) consigne 87 tests Node réussis après les derniers correctifs et la recette navigateur des sept pages à 1440, 390 et 320 px, avec 25 captures et contrôles du menu à 1060/1101 px. Les six raccourcis ont été vérifiés chacun en un clic ; aucune erreur JavaScript, requête externe ou action d'envoi constatée. Cette qualification locale G1 ne vaut pas validation métier utilisateur ; G2 reste partiel et G3 à G8 non acquis. Aucun Apache distant n'a exécuté le nouveau paquet pendant cette recette. Aucun achat, changement DNS/HTTPS, connexion Google ou déploiement n'est réalisé dans cette préparation.

## 2026-09-17 — Photo du court, tarifs des fiches et aperçu ADOC

- Exécution successive des fichiers de tests de la commande `check` pour éviter la lecture des sorties HTML pendant une reconstruction concurrente.

- Remplacement de la photographie d'accueil par le court fourni par le club, original conservé et attribution sans auteur inventé ; illustration Nicholas Bullett restante créditée séparément.
- Relevé structuré des neuf formules 2026–2027 après lecture visuelle des trois pages des deux PDF ; FAQ et formules de démonstration générées depuis ce même JSON. Conditions des 125/150 €, remise famille et informations absentes conservées comme points à confirmer.
- Ajout du quatrième aperçu ADOC, de son compteur de 2 000 caractères texte et lien compris et d'une préparation entièrement simulée après validation. Dépassement bloquant seulement ADOC, sans couper le contenu.
- Option Ten'Up « Non » par défaut, compatible avec les anciennes actualités ; toute modification demande enregistrement et nouvelle validation. Aucun compte, API, presse-papiers ou envoi ADOC réel ajouté.
- Création du [cadrage ADOC](api/adoc.md), alignement du socle, des consignes, du workflow et des guides de visite et de dépôt. Les trois archives sont dérivées de leurs sources respectives ; le paquet o2switch conserve dix fichiers et sa fermeture par défaut.

La [recette du paquet](docs/recette-demo-o2switch.md) consigne les vérifications de cette révision. Les résultats antérieurs ci-dessous restent ceux de leurs étapes ; ils ne sont pas présentés comme une qualification automatique des nouveaux ajouts. Aucun dépôt ni publication externe n'est effectué par l'agent.

## 2026-09-16 — Logo JPEG temporaire et actualités illustrées

- Intégration du logo JPEG fourni en conservant l'original ; rendu dérivé par CSS et construction des HTML, sans prétendre disposer d'une version vectorielle.
- Ajout d'une image ou affiche par actualité : fichier local JPEG/PNG/WebP, préparation JPEG bornée, description obligatoire et aperçu entier. Le titre reste requis ; le texte peut être vide avec une affiche.
- Conservation locale de l'image, remplacement et retrait, revalidation des changements, budgets de stockage et refus d'erreur sans écrasement de la sauvegarde précédente ; export JSON illustré et compatibilité des anciennes actualités sans image.
- Bouton volontaire pour charger l'affiche fournie dans l'éditeur de démonstration ; aucune actualité prévalidée ni annonce automatique. Import JSON réel toujours bloqué ; Facebook et WhatsApp restent simulés dans la présentation.
- Préparation du nouveau paquet complet pour le dépôt manuel de l'utilisateur, toujours dix fichiers avec images intégrées et maintenance active. Guide complété pour refermer une copie déjà déposée avant remplacement et conserver un seul témoin de maintenance.
- README, architecture, exigences, décisions, feuille de route, consignes et guides alignés ; le cadrage WhatsApp précise que le vrai lien du prototype protégé ne joint pas automatiquement une image.

Les 70 tests locaux réussissent, ainsi que les sept scénarios navigateur des visuels et le parcours global des sept pages, sans erreur JavaScript ni appel externe. La [recette du paquet](docs/recette-demo-o2switch.md) conserve les contrôles de cette révision et leurs limites. Aucun téléversement d'image serveur, envoi social ou dépôt d'hébergement n'est effectué par l'agent. Les originaux fournis restent intacts et aucun dossier réel d'adhérent n'est créé.

## 2026-09-16 — Présentation complète o2switch sous contrôle de l'utilisateur

- Prise en compte de l'adresse HTTP confirmée et du remplacement de la vitrine par la démonstration complète ; l'utilisateur réalise lui-même le dépôt, sans publication par l'agent.
- Génération d'une copie `demo-o2switch/` avec menus publics limités à la vitrine et au formulaire, cinq pages d'outils accessibles directement sans authentification et clés de stockage propres au navigateur.
- Conservation des données fictives, imports réels bloqués et actions Facebook/WhatsApp simulées ; aucun compte ni service métier réel ajouté.
- Ajout du paquet à dix fichiers, de son manifeste séparé et de la commande locale `npm.cmd run demo:hosting:package` ; fermeture Apache demandée par défaut via `maintenance.active`.
- Création du [guide de dépôt manuel](docs/publier-demo-o2switch.md) : extraction privée, sauvegarde, contrôle 503 avant copie, ouverture volontaire, fermeture et retrait des pages de démonstration lors du retour arrière. Documentation courante alignée ; ancienne archive de vitrine conservée.

Les 61 tests locaux réussissent. Le paquet à dix fichiers et le cycle 503/200/503 ont été contrôlés sur Apache 2.4 isolé, avec requêtes GET et HEAD. La [recette dédiée](docs/recette-demo-o2switch.md) consigne les résultats et les limites ; ces contrôles ne prouvent ni dépôt ni compatibilité Apache sur la cible. OIDC reste inactif et la migration du service réel est différée ; aucun changement DNS, HTTPS ou d'hébergement effectué par l'agent.

## 2026-09-16 — Connexion OIDC expérimentale, maquettage prioritaire

- Prise en compte du besoin confirmé de deux comptes : personnel administrateur et générique bureau. L'utilisateur demande ensuite de rester en maquette ; activation réelle et migration reportées après l'achat du nom de domaine.
- Préparation d'un service OIDC séparé sur `127.0.0.1:4175`, avec Authorization Code, PKCE et vérification de l'identité ; dépendance `openid-client` 6.8.8 et fichier de verrouillage ajoutés. Le projet complet demande Node.js 22.9.0 ou plus récent.
- Autorisations serveur fondées sur les deux couples `iss`/`sub`, sans inscription automatique. Les administrateurs accèdent au bureau et à une page des accès en lecture seule ; le compte générique reste limité au bureau.
- Sessions en mémoire bornées, expiration, déconnexion applicative et prise en compte des retraits d'accès ; configuration privée prévue, exemples inactifs.
- Conservation du prototype Basic sur 4173, de la visite fictive sur 4174 et du paquet de vitrine publique. La connexion ne crée ni stockage métier partagé ni formulaire d'inscription réel.
- Documentation courante alignée et renvois au [guide OIDC](docs/authentification-oidc.md), à sa [recette](docs/recette-oidc.md) et au [guide certificat](docs/certificat-et-connexion-bureau.md).

Les contrôles de cette couche sont consignés dans sa recette distincte ; les résultats des versions antérieures ne prouvent pas son fonctionnement chez un fournisseur réel. Aucun compte, secret réel, domaine ou certificat créé ; aucun accès d'hébergement ni déploiement effectué. Le code demeure expérimental et son activation est reportée.

## 2026-09-16 — Paquet public o2switch, vitrine seule

- Prise en compte du choix explicite de l'utilisateur : vitrine publique seule, sans pages du bureau ni visite fictive.
- Ajout de `npm.cmd run release:package` et de l'archivage ciblé : ZIP contenant exactement `index.html` à sa racine, avec ressources intégrées.
- Manifeste d'empreintes et tailles conservé séparément ; aucun `.htaccess`, lanceur ou serveur Node.js dans le paquet.
- [Guide de dépôt manuel](docs/deployer-vitrine-o2switch.md) et [recette locale](docs/recette-vitrine-o2switch.md) liés à la documentation courante ; workflow des inscriptions réaligné sur la proposition et la visite déjà disponibles.

Les 25 tests locaux ont réussi pendant cette préparation. Aucun accès à l'hébergement ni déploiement effectué ; adresse cible, racine et HTTPS restent à confirmer. Le choix du paquet n'est pas présenté comme un accord de mise en production par l'agent.

## 2026-09-16 — Visite fictive complète et partage du prototype

- Ajout d'une sortie `prototype/` séparée : sept pages reliées, visite guidée, formulaire fictif en cinq étapes, gestion d'exemples et communication entièrement simulée.
- Serveur local de visite sur le port 4174, sans comptes ; prototype protégé sur le port 4173 conservé avec ses accès fermés faute de configuration réelle.
- Jeux d'inscriptions et d'actualités fictifs stockés sous des clés dédiées ; horaires et groupes marqués comme exemples et ambiguïtés tarifaires conservées.
- Simulation d'import XLS/CSV par lot prédéfini sans fichier, export CSV des données de démo ; aucun import réel ni export XLS livré.
- Simulation des actions Facebook, WhatsApp et presse-papiers ; import JSON réel bloqué dans la visite.
- Préparation de l'archive de visite à partir d'une liste explicite, du guide et de la documentation des limites ; aucun compte, service métier ou collecte réelle ajouté.

Le [guide de visite](docs/visiter-prototype.md) explique le parcours ; la [recette dédiée](docs/recette-demo.md) consigne les contrôles réellement effectués. Les tests du prototype protégé ne sont pas présentés comme une validation automatique de cette nouvelle visite.

## 2026-09-16 — Imports et exports XLS / CSV prévus

- Ajout de l'exigence explicite d'importer et exporter les inscriptions en XLS et CSV depuis l'espace bureau ; XLSX proposé en complément.
- Description de la correspondance des colonnes, de l'aperçu des erreurs/doublons, de la confirmation avant import, des exports filtrés et des scénarios de recette.
- Alignement du processus, des exigences, du README, de l'architecture et de la feuille de route. Modification documentaire uniquement : aucune fonction développée, donnée importée ou mise en production.

## 2026-09-16 — Proposition du processus d'inscription

- Conservation du prompt de conception fourni et rédaction d'une [proposition de processus](docs/processus-inscriptions.md), accompagnée d'un exemple JSON fictif.
- Prise en compte du choix confirmé : formulaire adhérents distinct de la gestion privée du bureau.
- Cadrage du parcours conditionnel, des disponibilités, du traitement manuel des fiches papier et de la constitution des groupes ; contenu et modèle à valider avant développement.
- Alignement des documents du projet sur cette proposition, sans modification du code, création de compte réel, collecte ou mise en production. Le choix du stockage demeure ouvert ; SQLite est seulement recommandé.

La recette précédente concerne le prototype existant et ne valide pas les fonctions d'inscription proposées, qui ne sont pas implémentées.

## 2026-09-16 — Accès bureau et préparation des inscriptions

- Ajout d'un accueil du bureau et d'une page d'inscriptions réservée, sans formulaire ni collecte ; contenu attendu de l'utilisateur.
- Contrôle serveur local des quatre pages internes par HTTP Basic, avec comptes actifs de rôle `bureau` et vérification scrypt.
- Fermeture par défaut en l'absence de configuration valide ; configuration relue à chaque requête pour prendre en compte les retraits d'accès.
- Déplacement de l'aperçu des actualités vers une page privée ; la vitrine accessible sans connexion ne lit plus le stockage éditorial.
- Génération de cinq HTML de démonstration et de la seule vitrine dans `release/` ; guide d'accès bureau et documentation alignés.

Les 21 tests et les recettes navigateur sont consignés dans la [recette du prototype](docs/recette-prototype.md). Les comptes de recette sont éphémères, uniquement en mémoire. Aucun compte réel créé : les pages internes du serveur habituel restent fermées. Aucune mise en production ni collecte d'inscription.

## 2026-09-16 — Partage manuel WhatsApp

- Ajout d'un troisième aperçu, destiné à WhatsApp, et de commandes d'ouverture ou de copie du message après validation.
- Choix des groupes et confirmation d'envoi laissés au responsable dans WhatsApp ; aucune automatisation ni attestation de livraison.
- Contrôle de la révision avant partage et désactivation lorsque le formulaire contient des modifications non enregistrées.
- Repli vers la copie pour les liens longs et texte sélectionnable si le presse-papiers est indisponible.
- Conservation du stockage v1 et de la remise en brouillon à l'import ; documentation du partage manuel et des inconnues concernant les groupes.

Les contrôles initiaux ont réussi ; la [recette du prototype](docs/recette-prototype.md) présente l'état courant après ajout de l'espace bureau. L'ouverture de WhatsApp et le presse-papiers ont été simulés pour ces tests ; aucun essai connecté, envoi réel ou résultat de réception dans un groupe n'est affirmé ici.

## 2026-09-16 — Reprise locale et préparation du prototype

- Inspection de la passation et des pièces locales ; identification de l'absence du dernier HTML autonome annoncé.
- Préparation d'une source éditable à partir du pack disponible, avec correction de l'adresse de contact et génération des ressources intégrées.
- Préparation d'une seconde page de communication avec brouillons, validation, stockage local et export/import JSON ; relais Facebook simulé.
- Séparation de la démonstration locale et de la vitrine seule préparée pour une éventuelle publication.
- Création du socle documentaire et des consignes persistantes de contrôle utilisateur ; conservation des documents historiques.

Contrôles locaux et recette navigateur consignés dans la [recette du prototype](docs/recette-prototype.md). Aucune publication o2switch ni Facebook n'a été effectuée dans le cadre de cette préparation.

## 2026-09-15 — Référence historique

Le [dossier de reprise](TC_Longages_Dossier_Reprise_Codex_2026-09-15.md) décrit une vitrine initiale, des erreurs d'accès aux images et une correction autonome préparée mais non publiée au dernier contrôle de cette session. Ces constats sont datés et ne constituent pas une vérification de l'état public actuel.

## 2026-10-04 — Suivi simplifié et transfert de préproduction

- Quatre phases actives ; ancien découpage, décisions et libellés de critères conservés. Brouillon restitué sans confirmation automatique.
- Archive Drupal et outils transférés, empreintes vérifiées sur le serveur ; 26 687 fichiers extraits et relus, racine Apache fermée.
- Première installation arrêtée avant écriture des paramètres et de la base : connexion SQL applicative refusée (1045). Le mot de passe changé personnellement doit être synchronisé dans le fichier privé.

## Complément courriels de recette — 18 octobre

Développement local des invitations Bureau, du lien natif de création de mot de passe et des notifications de demande fictive au club. Contrôles locaux : 20 de service, 11 HTTP avec OAuth TC, 38 catalogue/formulaire, 18 première saisie du mot de passe. Installation et courriels hébergés encore à vérifier. Agenda enrichi et personnalisation ajoutés au cadrage V2, non développés.

Correction de l’écran Saison et tarifs signalée en recette : colonnes ajustées à la largeur disponible, champs de taille fluide, formules empilées avec leurs libellés sur mobile et lien de test séparé du texte.

### Livraison V2 préproduction du 19 octobre 2026

Aperçus et tarifs livrés (244 fichiers vérifiés), invitations/notifications installées et destinataires configurés en privé. Sauvegarde/restauration et six contrôles techniques CI réussis. Recette navigateur et envois réels non effectués ; catalogue hébergé encore en brouillon. Production exclue.

- 22 octobre : compléments locaux en qualification — connexion Contacts Google administrateur en lecture seule et action explicite de réinitialisation du mot de passe depuis le Bureau.


## 22 octobre — connexion Google Contacts qualifiée en préproduction

Consentement personnel et lecture effective du libellé `Adhérents_2026_2027` vérifiés : 21 contacts annoncés, aperçu préparé avec filtrage de recette. Aucun destinataire éligible et envoi désactivé ; aucune modification des contacts, aucun courriel ni changement de production. Voir [les preuves](data/google-accounts-verification.json).


Complément de recette du 22 octobre : adresse famille ajoutée au libellé sur demande explicite (22 contacts). Un courriel Google-source envoyé uniquement à cette adresse, accepté par le serveur ; réception à confirmer. Lien vers l’inscription fictive vérifié. Voir le reçu Google et comptes ; aucune modification de production.


## Personnalisation des communications — 22 octobre

22 octobre — Développement local des variantes de titres/textes Site, Facebook, WhatsApp et Courriel, aperçus et copie par canal. Courriels HTML avec boutons personnels Oui/Non/Incertain, nombre de personnes en liste et confirmation web. Livré en préproduction après six contrôles CI réussis ; variantes et aperçu HTML contrôlés, un envoi à l’adresse famille accepté. Réception et parcours personnel restant à confirmer. Voir [preuves](data/channel-rsvp-verification.json).

Correctif livré et vérifié en préproduction (CI 39848295978 réussie) : URL des ressources de participation suffixées par leur empreinte pour éviter un ancien script en cache, décodage des fragments encodés par les messageries. Réception du mail confirmée. Erreur reproduite avant correctif ; trois choix et confirmation fictive vérifiés après correctif. Réessai personnel restant.

## Plafond à dix personnes — 22 octobre

Demande explicite : dix personnes maximum par réponse, répondant compris. Développement local : limite partagée formulaire/serveur et tests de frontière 10/11, refus sans mutation. Réponse personnelle vérifiée en préproduction avant intervention : Oui pour six personnes. Livré en préproduction après six contrôles CI réussis ; 34 tests HTTP, dont acceptation de 10 et refus de 11 sans mutation. Liste 1 à 10 vérifiée dans Chrome, réponse personnelle six personnes conservée.

## Tableau tarifaire de l’accueil — 22 octobre

V2-TARIFS-01 : le rendu traite désormais indépendamment le lien d’adhésion et le tableau des tarifs, depuis le seul catalogue publié. Ancienne ligne adulte et note obsolète remplacées. Livré en préproduction après six contrôles CI réussis ; dix formules vérifiées sur les deux adresses d’accueil. Empreintes identiques des cinq dossiers et du catalogue avant/après : aucune écriture des tarifs historiques.

## 15 novembre 2026 — Qualification de la PR 26

La CI vérifie la destination Agenda du Bureau en mode équipes désactivées, puis les pages privées par rôle. Les verrous de maintenance bêta et V2 intègrent les correctifs Symfony. La V2 utilise Simple OAuth 6.1.4. La copie bêta historique reste figée et son intégrité reste contrôlée. La CI installe le verrou de maintenance dans une copie jetable de cette bêta et audite également le verrou V2.


## 18 novembre 2026 — candidate locale Contacts et Bureau

Navigation commune, rapports en lecture seule et variantes de communication facultatives. Candidate non déployée ; voir [le dossier](docs/bureau-ux-contacts.md).


## 19 novembre 2026 — préparation Gmail

Candidat local : transport Gmail pour les communications, accord distinct des contacts, protection contre les doublons et conservation des liens personnels. 32 contrôles simulés réussis ; recette hébergée et livraison non encore réalisées. Voir [le dossier](docs/gmail-communications.md).

## 18 novembre 2026 — agenda public

Correction de la divergence Bureau/calendrier public : ajout d’une grille mensuelle en lecture seule des événements associés à une actualité publiée. Agenda Google conservé en complément, aucun envoi ni changement des réponses. Voir [le diagnostic et les contrôles](docs/agenda-public.md).
