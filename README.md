<<<<<<< HEAD
# e_scolarite
=======
# Projet e-Scolarité

## Introduction
Ce projet est une application web de gestion de scolarité, nommée "e-Scolarité", développée conformément au cahier des charges fourni. L'objectif est de centraliser et digitaliser les processus administratifs, pédagogiques et financiers d'un établissement scolaire.

## Stack Technique
| Composant | Technologie | Version | Rôle |
| :--- | :--- | :--- | :--- |
| **Backend** | Django (Python) | 5.2.9 | Logique métier, ORM, Sécurité |
| **Frontend** | Bootstrap 5 & JavaScript | 5.3.0 | Interface utilisateur, Responsivité |
| **Base de Données** | PostgreSQL (simulé par SQLite pour le développement) | - | Stockage des données |
| **Formulaires** | Django-Crispy-Forms & Crispy-Bootstrap5 | 2.5 | Rendu des formulaires Bootstrap |

## Architecture Modulaire
L'application est structurée en plusieurs applications Django pour garantir l'évolutivité et la modularité :
1.  **`accounts`** : Gestion des utilisateurs et de l'authentification (modèle `User` personnalisé avec rôles).
2.  **`school`** : Gestion des entités de base (Classes, Matières, Élèves, Enseignants).
3.  **`pedagogy`** : Gestion des notes, absences et emplois du temps.
4.  **`finance`** : Gestion de la facturation et des paiements.
5.  **`communication`** : (Prévu) Messagerie interne et notifications.

## Installation et Démarrage
### Prérequis
*   Python 3.11+
*   `pip` (gestionnaire de paquets Python)

### Étapes
1.  **Cloner le dépôt** (Simulé par le répertoire de travail actuel)
    \`\`\`bash
    cd /home/ubuntu/e_scolarite
    \`\`\`

2.  **Créer et activer l'environnement virtuel**
    \`\`\`bash
    python3 -m venv venv
    source venv/bin/activate
    \`\`\`

3.  **Installer les dépendances**
    \`\`\`bash
    pip install django djangorestframework django-cors-headers django-crispy-forms crispy-bootstrap5 psycopg2-binary Pillow
    \`\`\`

4.  **Exécuter les migrations**
    \`\`\`bash
    python3 manage.py migrate
    \`\`\`

5.  **Créer un superutilisateur** (pour accéder à l'interface d'administration)
    \`\`\`bash
    python3 manage.py createsuperuser
    # Nom d'utilisateur: admin
    # Mot de passe: admin123 (créé via le script de peuplement)
    \`\`\`

6.  **Peupler la base de données (Optionnel)**
    \`\`\`bash
    python3 populate_db.py
    \`\`\`

7.  **Lancer le serveur de développement**
    \`\`\`bash
    python3 manage.py runserver 0.0.0.0:8000
    \`\`\`
    L'application sera accessible à l'adresse `http://127.0.0.1:8000/`.

## Améliorations Proposées
Conformément à la demande, les améliorations suivantes ont été intégrées ou sont recommandées :
*   **Interface Utilisateur Professionnelle** : Utilisation de Bootstrap 5 avec une mise en page de type tableau de bord moderne.
*   **Tableaux de Bord Interactifs** : Intégration de **Chart.js** dans le template `dashboard.html` pour des visualisations de données (ex: performance des élèves, répartition par niveau).
*   **Architecture Orientée API** : L'installation de `djangorestframework` prépare le terrain pour une **API RESTful** complète, essentielle pour l'interopérabilité et l'évolutivité (point 5. Besoins Non-Fonctionnels).
*   **Gestion des Rôles (RBAC)** : Le modèle `User` personnalisé dans `accounts` permet une gestion fine des droits d'accès pour les six profils définis (Admin, Enseignant, Élève, Parent, Vie Scolaire, Comptable).

## Conclusion
Le projet est prêt pour la phase de développement fonctionnel complet. L'architecture est modulaire, sécurisée et utilise les technologies demandées pour garantir une solution robuste et professionnelle.

## Nouvelles Fonctionnalités : Gestion Scolaire (Module `school`)
Le module `school` a été enrichi avec les fonctionnalités complètes de gestion des classes et des inscriptions :

### 1. Gestion des Classes (`Classroom`)
*   **Liste des classes** : Visualisation de toutes les classes avec leur niveau, capacité et nombre d'élèves inscrits.
*   **Création/Modification** : Formulaires Bootstrap pour définir le nom, le niveau et la capacité maximale.
*   **Suppression** : Système de confirmation sécurisé avant suppression.

### 2. Gestion des Inscriptions (`Student`)
*   **Workflow d'inscription** : Création simultanée d'un compte utilisateur (`User`) et d'un profil élève (`Student`).
*   **Dossier Élève** : Gestion des informations personnelles, académiques (matricule, classe) et lien avec le parent/tuteur.
*   **Édition complète** : Possibilité de modifier les informations de l'élève et ses identifiants de connexion.
*   **Suppression en cascade** : La suppression d'un élève entraîne proprement la suppression de son compte utilisateur associé.

### 3. Interface Utilisateur
*   Utilisation de **Django-Crispy-Forms** pour des formulaires élégants et responsives.
*   Intégration de **Bootstrap Icons** pour une navigation intuitive.
*   Système de **messages flash** (Django Messages) pour confirmer les actions de l'utilisateur (succès, erreur).

## Module Pédagogique (`pedagogy`)
Le module pédagogique permet désormais une gestion complète des résultats et de l'assiduité des élèves :

### 1. Gestion des Notes (`Grade`)
*   **Saisie des notes** : Interface dédiée pour enregistrer les notes par élève, matière et période (trimestre/semestre).
*   **Suivi visuel** : Utilisation de badges de couleur (vert pour la moyenne, rouge en dessous) pour une lecture rapide des performances.
*   **Historique** : Liste chronologique des notes enregistrées avec possibilité de modification et suppression.

### 2. Gestion des Absences et Retards (`Attendance`)
*   **Registre d'appel** : Saisie simplifiée des absences, retards et présences.
*   **Justifications** : Système permettant de marquer une absence comme justifiée avec un motif détaillé.
*   **Indicateurs visuels** : Statuts colorés pour distinguer rapidement les types d'incidents de présence.

### 3. Améliorations UX
*   Intégration complète dans la barre de navigation latérale.
*   Formulaires optimisés avec **Django-Crispy-Forms**.
*   Utilisation de **Bootstrap Icons** pour une interface plus intuitive.

## Module Financier (`finance`)
Le module financier assure la gestion de la trésorerie et le suivi des frais de scolarité :

### 1. Gestion des Factures (`Invoice`)
*   **Génération de factures** : Création de frais personnalisés pour chaque élève avec date d'échéance.
*   **Suivi des impayés** : Calcul automatique du montant total des impayés affiché sur le tableau de bord financier.
*   **Statuts de paiement** : Distinction claire entre les factures payées et celles en attente.

### 2. Gestion des Paiements (`Payment`)
*   **Enregistrement des règlements** : Saisie des paiements avec choix de la méthode (Espèces, Virement, Carte).
*   **Mise à jour automatique** : Une facture est automatiquement marquée comme "Payée" dès que le montant total des paiements associés atteint le montant de la facture.
*   **Historique comptable** : Journal complet de tous les paiements effectués dans l'établissement.

### 3. Améliorations UX
*   Bouton de paiement rapide directement depuis la liste des factures.
*   Récapitulatif financier en temps réel.
*   Interface sécurisée pour le profil Comptable.
>>>>>>> ca5ba7b (1er commit)
