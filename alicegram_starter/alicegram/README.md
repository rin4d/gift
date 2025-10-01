# alicegram — mini réseau social privé (Django)

### 1) installer
```bash
python -m venv .venv && source .venv/bin/activate  # (Windows: .venv\Scripts\activate)
pip install -r requirements.txt
```

### 2) config rapide
- (optionnel) dans ton shell: `set ALLOWED_USERNAMES=rinad,alice` (Windows) ou `export ALLOWED_USERNAMES=rinad,alice` (mac/linux)
- (optionnel) `export DJANGO_SECRET_KEY="change-moi"`

### 3) init
```bash
python manage.py migrate
python manage.py createsuperuser  # crée un compte (toi), puis va au /admin pour créer le compte d'alice
```

### 4) lancer
```bash
python manage.py runserver
```
Va sur http://127.0.0.1:8000 — login (les pages sont privées et limitées aux pseudos whitelists).

### 5) features
- feed commun (photos **ou** vidéos + légende)
- commentaires sous chaque post
- page profil : avatar + pseudo affiché + bio
- tout est privé et limité à 2 pseudos (modifiable dans `settings.ALLOWED_USERNAMES`)

### 6) structure
- `posts`: Post, Comment, feed + création post + ajout commentaire
- `accounts`: Profile, édition profil
- fichiers upload -> `media/` (images, vidéos). **Assure-toi d’installer Pillow**

### 7) à venir (idées)
- likes 💛, stories, filtres "juste photo / juste vidéo", albums, notif
- importer musique d’un post (auto play off), thèmes custom par profil
