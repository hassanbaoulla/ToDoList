# TodoList

Une application de gestion de tâches simple et efficace développée avec Django.

## Description

TodoList est une application web qui permet aux utilisateurs de créer, gérer et suivre leurs tâches quotidiennes. Cette application offre une interface simple et intuitive pour organiser votre travail et vos activités personnelles.

## Fonctionnalités

- Création de nouvelles tâches
- Liste de toutes les tâches
- Marquer les tâches comme complétées
- Suppression de tâches
- Interface utilisateur responsive et moderne

## Installation

### Prérequis

- Python 3.8 ou supérieur
- pip (gestionnaire de packages Python)

### Étapes d'installation

1. Clonez le dépôt :
```bash
git clone https://github.com/hassanbaoulla/ToDoList.git
cd TodoList
```

2. Créez un environnement virtuel (recommandé) :
```bash
python -m venv venv
```

3. Activez l'environnement virtuel :
- Sur Windows :
```bash
venv\Scripts\activate
```
- Sur Linux/Mac :
```bash
source venv/bin/activate
```

4. Installez les dépendances :
```bash
pip install -r requirements.txt
```

5. Exécutez les migrations :
```bash
python manage.py migrate
```

6. Lancez le serveur de développement :
```bash
python manage.py runserver
```

7. Ouvrez votre navigateur et accédez à http://127.0.0.1:8000/

## Structure du projet

```
TodoList/
├── manage.py              # Script de gestion Django
├── project/               # Configuration du projet
│   ├── settings.py        # Paramètres du projet
│   ├── urls.py            # URLs principales
│   └── wsgi.py            # Configuration WSGI
├── todo/                  # Application principale
│   ├── models.py          # Modèles de données
│   ├── views.py           # Vues
│   ├── forms.py           # Formulaires
│   └── urls.py            # URLs de l'application
├── templates/             # Templates HTML
└── static/                # Fichiers statiques
```

## Technologies utilisées

- Python 3.x
- Django 4.x
- HTML5
- CSS3
- JavaScript

## Auteur

Hassan Dev


