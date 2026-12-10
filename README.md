# 💧 Clair'Eau

> **L'eau de ma commune, en clair** : Clair'Eau rassemble les données publiques sur l'eau (qualité de l'eau du robinet, rivières, nappes, restrictions sécheresse) et les explique sans jargon, en quelques secondes.

**Clair'Eau est un projet open source** développé ticket après ticket, avec une revue de code systématique.

Le squelette fonctionne déjà de bout en bout (base → API → règles de lecture des analyses → interface). Les fonctionnalités manquantes sont marquées dans le code par :

```python
# TODO: À implémenter par le développeur (EAU-0XX)
```

… et chaque `EAU-0XX` correspond à une User Story détaillée dans le [backlog du wiki](https://github.com/beezzy-coach/Clair-Eau/wiki/Backlog) et à une **issue GitHub** suivie sur le **kanban du projet**.

> 💡 **Pas besoin d'appeler les API publiques pour commencer.** Le seed injecte 8 communes et 12 mois d'analyses **factices** (`USE_MOCK_DATA=true`). Les tickets « api & intégration » branchent ensuite les vraies sources : Hub'Eau, VigiEau et l'API Géo.

---

## 🧱 Stack

| Couche | Techno |
|---|---|
| Frontend | React 18, TypeScript, Vite, React Router |
| Backend | Python 3.12, FastAPI, Pydantic v2 |
| Base de données | PostgreSQL 16 + PostGIS, SQLAlchemy 2, Alembic |
| Tests | pytest (+ doctests), TestClient FastAPI |
| Infra locale | Docker Compose |
| Sources de données | [Hub'Eau](https://hubeau.eaufrance.fr/) (eau potable, hydrométrie, piézométrie), [VigiEau](https://vigieau.gouv.fr/) (sécheresse), [API Géo](https://geo.api.gouv.fr/) (communes) |

## 🚀 Démarrage rapide

**Prérequis :** [Docker Desktop](https://www.docker.com/products/docker-desktop/) et Git. C'est tout.

```bash
git clone https://github.com/beezzy-coach/Clair-Eau.git
cd Clair-Eau
cp .env.example .env
docker compose up --build
```

Puis ouvrir :

| Service | URL |
|---|---|
| 🖥️ Application | http://localhost:5173 |
| 📘 API — doc interactive (Swagger) | http://localhost:8000/docs |
| 🔌 API — santé | http://localhost:8000/health |
| 💧 API — eau de Rennes | http://localhost:8000/api/communes/35238/eau-potable |
| 🗄️ Adminer (UI SQL) | http://localhost:8080 — système *PostgreSQL*, serveur `db`, utilisateur/mot de passe/base `claireau` |

Au démarrage, le backend applique les migrations et injecte les **données de démo** : 8 communes (Rennes, Lyon, Toulouse, Châteaudun…) avec une analyse par mois sur 12 mois. Châteaudun a des nitrates proches de la limite, Montluçon est en restriction « crise » : de quoi tester tous les cas.

### Sans Docker (optionnel)

```bash
# Terminal 1 — base de données seule
docker compose up db

# Terminal 2 — API
cd backend
python -m venv .venv && source .venv/bin/activate   # Windows : .venv\Scripts\activate
pip install -r requirements-dev.txt
alembic upgrade head && python -m app.seed
uvicorn app.main:app --reload

# Terminal 3 — frontend
cd frontend
npm install
npm run dev
```

> 💡 Si l'API n'est pas joignable, le frontend affiche des **données factices** (avec un bandeau d'avertissement) : vous pouvez travailler sur l'UI seule.

### Commandes utiles

```bash
cd backend && pytest                    # tests (dont les doctests de app/services)
cd backend && ruff check . && mypy app  # lint + typage
cd backend && alembic revision --autogenerate -m "..."   # nouvelle migration
cd frontend && npm run build            # build de production du front
docker compose down -v                  # tout arrêter ET effacer la base
```

## 📚 Documentation

Toute la documentation du projet vit dans le **[wiki](https://github.com/beezzy-coach/Clair-Eau/wiki)**. Chaque membre de l'équipe peut la compléter et la corriger directement, sans passer par une Pull Request (règles dans [CONTRIBUTING.md](CONTRIBUTING.md#documentation-wiki)).

| Page du wiki | Contenu |
|---|---|
| [Cahier des charges](https://github.com/beezzy-coach/Clair-Eau/wiki/Cahier-des-charges) | Personas, règles métier, périmètre, glossaire |
| [Architecture technique](https://github.com/beezzy-coach/Clair-Eau/wiki/Architecture) | Modèle de données, API, arborescence |
| [Maquettes](https://github.com/beezzy-coach/Clair-Eau/wiki/Maquettes) | Maquettes texte des écrans |
| [Backlog](https://github.com/beezzy-coach/Clair-Eau/wiki/Backlog) | User Stories classées par difficulté |
| [Données publiques](https://github.com/beezzy-coach/Clair-Eau/wiki/Donnees-publiques) | Hub'Eau, VigiEau, API Géo : routes, limites, licences — **à lire avant tout ticket de données** || [Contribuer](CONTRIBUTING.md) | Prendre un ticket, workflow Git, revue de code, documentation |

## ✅ Avancement

L'état des fonctionnalités (fait / à faire) est tenu à jour sur la [page d'accueil du wiki](https://github.com/beezzy-coach/Clair-Eau/wiki), et le détail ticket par ticket dans les [issues](https://github.com/beezzy-coach/Clair-Eau/issues).

## 💬 Communication

L'équipe échange dans **[Discussions](https://github.com/beezzy-coach/Clair-Eau/discussions)** (annonces, questions techniques, entraide, idées, points hebdo, sondages). Présentez-vous dans le message de bienvenue épinglé ! Les règles d'usage sont dans [CONTRIBUTING.md](CONTRIBUTING.md).

## 🤝 Contribuer

Lisez [CONTRIBUTING.md](CONTRIBUTING.md), choisissez un ticket 🟢 dans la colonne **À faire** du kanban et lancez-vous !

## 📄 Licence

MIT.
