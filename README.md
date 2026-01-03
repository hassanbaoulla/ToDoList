# TodoList

Une application de gestion de tâches simple et efficace développée avec Django, implémentée avec des vues basées sur les classes (CBV) et des vues basées sur les fonctions (FBV).

## Description

TodoList est une application web qui permet aux utilisateurs de créer, gérer et suivre leurs tâches quotidiennes. Cette application offre une interface simple et intuitive pour organiser votre travail et vos activités personnelles.

## Fonctionnalités

- Création de nouvelles tâches
- Liste de toutes les tâches
- Marquer les tâches comme complétées
- Mise à jour des tâches existantes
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
│   ├── views.py           # Vues (CBV et FBV)
│   ├── forms.py           # Formulaires
│   └── urls.py            # URLs de l'application
├── templates/             # Templates HTML
│   ├── base.html          # Template de base
│   └── pages/             # Templates des pages
│       ├── home.html      # Page d'accueil
│       ├── update.html    # Page de mise à jour
│       └── delete.html    # Page de suppression
└── static/                # Fichiers statiques
    └── css/               # Feuilles de style
        └── style.css      # Styles CSS
```

## Implémentation avec les Vues Basées sur les Classes (CBV)

L'application utilise des vues basées sur les classes (Class-Based Views) pour implémenter les fonctionnalités CRUD (Create, Read, Update, Delete).

### 1. TaskListView (Liste des tâches)

Cette vue affiche toutes les tâches de l'application, triées par date de création (du plus récent au plus ancien).

```python
class TaskListView(ListView):
    model = Task
    template_name = 'pages/home.html'
    context_object_name = 'tasks'
    ordering = ['-created']
```

- `model`: Spécifie le modèle à utiliser (Task)
- `template_name`: Le template à utiliser pour afficher la vue
- `context_object_name`: Le nom de la variable dans le contexte qui contiendra la liste des tâches
- `ordering`: L'ordre de tri des tâches

### 2. TaskCreateView (Création d'une tâche)

Cette vue permet de créer une nouvelle tâche.

```python
class TaskCreateView(CreateView):
    model = Task
    form_class = TaskForm
    template_name = 'pages/home.html'
    success_url = reverse_lazy('home')
```

- `model`: Spécifie le modèle à utiliser (Task)
- `form_class`: Le formulaire à utiliser pour créer la tâche
- `template_name`: Le template à utiliser pour afficher le formulaire
- `success_url`: L'URL vers laquelle rediriger après une création réussie

### 3. TaskUpdateView (Mise à jour d'une tâche)

Cette vue permet de mettre à jour une tâche existante.

```python
class TaskUpdateView(UpdateView):
    model = Task
    form_class = TaskForm
    template_name = 'pages/update.html'
    success_url = reverse_lazy('home')
```

- `model`: Spécifie le modèle à utiliser (Task)
- `form_class`: Le formulaire à utiliser pour mettre à jour la tâche
- `template_name`: Le template à utiliser pour afficher le formulaire de mise à jour
- `success_url`: L'URL vers laquelle rediriger après une mise à jour réussie

### 4. TaskDeleteView (Suppression d'une tâche)

Cette vue permet de supprimer une tâche existante.

```python
class TaskDeleteView(DeleteView):
    model = Task
    template_name = 'pages/delete.html'
    success_url = reverse_lazy('home')
```

- `model`: Spécifie le modèle à utiliser (Task)
- `template_name`: Le template à utiliser pour afficher la confirmation de suppression
- `success_url`: L'URL vers laquelle rediriger après une suppression réussie

## Implémentation avec les Vues Basées sur les Fonctions (FBV)

L'application contient également des exemples de vues basées sur les fonctions (Function-Based Views) qui sont commentées dans le fichier views.py. Ces vues peuvent être activées en décommentant le code correspondant.

### 1. home (Liste des tâches et création)

Cette fonction affiche toutes les tâches et permet de créer une nouvelle tâche.

```python
def home(request):
    tasks = Task.objects.all().order_by('-created')
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    context={'tasks': tasks, 'form': TaskForm()}
    return render(request, 'pages/home.html', context)
```

- Récupère toutes les tâches triées par date de création
- Si la méthode de la requête est POST, traite le formulaire
- Si le formulaire est valide, sauvegarde la tâche et redirige vers la page d'accueil
- Rend le template avec le contexte contenant les tâches et le formulaire

### 2. updateTask (Mise à jour d'une tâche)

Cette fonction permet de mettre à jour une tâche existante.

```python
def updateTask(request, id):
    task_item = Task.objects.get(id=id)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task_item)
        if form.is_valid():
            form.save()
            return redirect('home')
    context = {'form': TaskForm(instance=task_item)}
    return render(request, 'pages/update.html', context)
```

- Récupère la tâche à mettre à jour
- Si la méthode de la requête est POST, traite le formulaire
- Si le formulaire est valide, sauvegarde les modifications et redirige vers la page d'accueil
- Rend le template avec le contexte contenant le formulaire pré-rempli

### 3. deleteTask (Suppression d'une tâche)

Cette fonction permet de supprimer une tâche existante.

```python
def deleteTask(request, id):
    task_item = Task.objects.get(id=id)
    if request.method == 'POST':
        task_item.delete()
        return redirect('home')
    context = {task_item: Task.objects.get(id=id)}
    return render(request, 'pages/delete.html', context)
```

- Récupère la tâche à supprimer
- Si la méthode de la requête est POST, supprime la tâche et redirige vers la page d'accueil
- Rend le template avec le contexte contenant la tâche à supprimer

## Configuration des URLs

Les URLs sont configurées dans le fichier todo/urls.py. Deux configurations sont disponibles : une pour les CBV et une pour les FBV.

### Configuration pour les CBV (activée par défaut)

```python
urlpatterns = [
    path('', views.TaskListView.as_view(), name='home'),
    path('add/', views.TaskCreateView.as_view(), name='addtask'),
    path('update/<int:pk>/', views.TaskUpdateView.as_view(), name='updatetask'),
    path('delete/<int:pk>/', views.TaskDeleteView.as_view(), name='deletetask'),
]
```

### Configuration pour les FBV (commentée)

```python
urlpatterns = [
    path('', views.home, name='home'),
    path('update/<int:id>/', views.updateTask, name='updatetask'),
    path('delete/<int:id>/', views.deleteTask, name='deletetask'),
]
```

## Modèle de données

Le modèle Task est défini dans le fichier todo/models.py :

```python
class Task(models.Model):
    title = models.CharField(max_length=200, unique=True)
    completed = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
```

- `title`: Le titre de la tâche (champ de texte unique)
- `completed`: Indique si la tâche est complétée (booléen, faux par défaut)
- `created`: La date et l'heure de création de la tâche (automatiquement définie à la création)

## Formulaires

Le formulaire TaskForm est défini dans le fichier todo/forms.py :

```python
class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'completed']
```

Ce formulaire est basé sur le modèle Task et inclut les champs title et completed.

## Différences entre CBV et FBV

### Vues Basées sur les Classes (CBV)

**Avantages :**
- Code plus structuré et organisé
- Réutilisation facilitée grâce à l'héritage
- Fonctionnalités intégrées (pagination, filtrage, etc.)
- Séparation claire des responsabilités (GET, POST, etc.)

**Inconvénients :**
- Courbe d'apprentissage plus raide
- Moins flexible pour des cas d'utilisation très spécifiques
- Débogage parfois plus complexe

### Vues Basées sur les Fonctions (FBV)

**Avantages :**
- Plus simple à comprendre pour les débutants
- Plus flexible pour des cas d'utilisation spécifiques
- Débogage généralement plus simple

**Inconvénients :**
- Code plus répétitif
- Moins structuré
- Moins de fonctionnalités intégrées

## Technologies utilisées

- Python 3.x
- Django 4.x
- HTML5
- CSS3
- JavaScript

## Auteur

Hassan_Dev

## Licence

Ce projet est sous licence MIT.
