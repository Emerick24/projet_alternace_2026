# Gestionnaire de tâches

Petit projet web réalisé avec Flask et SQLite permettant de gérer des tâches directement depuis une interface web.

---

## Fonctionnalités

- Ajouter une tâche
- Modifier une tâche
- Supprimer une tâche
- Afficher toutes les tâches
- Afficher les 3 dernières tâches sur la page d'accueil
- Sauvegarde des données avec SQLite

---

## Technologies utilisées

- Python
- Flask
- SQLite
- HTML
- CSS

---

## Structure du projet

```plaintext
task-manager/
|
|-- app.py
|-- tasks.db
|-- README.md
|
|-- templates/
|   |-- index.html
|   |-- tasks.html
|   |-- add_task.html
|   |-- edit.html
|
|-- static/
|   |-- css/
|       |-- style.css
```

---

## Installation

### 1. Installer Python

Télécharger Python depuis le site officiel :
https://www.python.org/

---

### 2. Installer Flask

```bash
pip install flask
```

---

### 3. Lancer le projet

```bash
py app.py
```

---

### 4. Ouvrir le navigateur

```plaintext
http://127.0.0.1:5000
```

---

## Fonctionnement du projet

Le projet utilise Flask pour gérer :

- les routes
- les formulaires
- l'affichage dynamique des pages HTML

Les données sont stockées dans une base SQLite :

```plaintext
tasks.db
```

Chaque tâche contient :

- un identifiant
- un titre
- une description
- une importance

---

## Fonctionnement CRUD

### Ajouter une tâche

Utilisation d'un formulaire HTML et d'une requête SQL :

```sql
INSERT INTO tasks
```

---

### Lire les tâches

Récupération des données avec :

```sql
SELECT * FROM tasks
```

---

### Modifier une tâche

Modification des données avec :

```sql
UPDATE tasks
```

---

### Supprimer une tâche

Suppression des données avec :

```sql
DELETE FROM tasks
```

---

## Ce que j'ai appris

Grâce à ce projet, j'ai appris :

- les bases de Flask
- le fonctionnement des routes
- les bases HTML
- les bases CSS
- les formulaires HTML
- le moteur de templates Jinja
- l'utilisation de SQLite avec Python
- les opérations CRUD :
  - Create
  - Read
  - Update
  - Delete
- l'organisation d'un projet web
- la gestion d'une base de données locale

---

## Améliorations possibles

- système de connexion utilisateur
- tri des tâches
- catégories
- dates d'échéance
- déploiement Linux
- responsive design amélioré

---

## Auteur

Projet réalisé par Emerick Bus dans le cadre d'un apprentissage du développement web avec Flask.
