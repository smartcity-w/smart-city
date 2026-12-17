# Ville intelligente – Blockchain urbaine adaptative

Projet de démarrage pour une équipe de 4 membres. Cette version connecte un backend Python à un nœud local Hyperledger Besu avec Web3.py.

## Architecture

- **Hyperledger Besu** : réseau blockchain, blocs et transactions.
- **Python + FastAPI** : réception des données, classification, réputation et politique adaptative de validation applicative.
- **Web3.py** : communication entre Python et Besu via JSON-RPC.
- **Solidity + Hardhat** : contrats intelligents ERC-20, ERC-721, gouvernance et alertes.
- **React** : portail de gestion urbaine.
- **Dash + Plotly** : tableau de bord de supervision et d'analyse.

> Important : le consensus adaptatif Python est une couche de validation applicative. Il ne remplace pas automatiquement le consensus natif de Besu. Le fichier Docker utilise le mode `dev` pour tester rapidement la connexion. Un réseau QBFT à plusieurs validateurs devra être configuré séparément pour les expériences multi-acteurs.

## 1. Logiciels nécessaires

Installer :
- Python 3.11 ou 3.12
- Node.js LTS (avec npm)
- Git
- Docker Desktop
- Visual Studio Code (recommandé)

## 2. Démarrer Hyperledger Besu

À la racine du projet :

```bash
docker compose up -d besu
```

Point d'accès JSON-RPC : `http://127.0.0.1:8545`

Ce nœud est destiné au développement local uniquement. Ne publiez pas son interface RPC sur Internet.

## 3. Installer et démarrer le backend Python

Dans PowerShell :

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn app.api.main:app --reload
```

Dans Git Bash :

```bash
python -m venv .venv
source .venv/Scripts/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
uvicorn app.api.main:app --reload
```

Adresses utiles :
- API : http://127.0.0.1:8000
- Documentation interactive : http://127.0.0.1:8000/docs
- Vérification du backend : http://127.0.0.1:8000/health
- État de connexion à Besu : http://127.0.0.1:8000/blockchain/status

## 4. Démarrer le tableau de bord Dash

Dans un autre terminal, activez l'environnement `.venv` puis :

```bash
python dashboard_dash/app.py
```

Ouvrir http://127.0.0.1:8050

## 5. Démarrer le portail React

Dans un autre terminal :

```bash
cd frontend_react
npm install
npm run dev
```

Ouvrir l'adresse indiquée par Vite (généralement http://127.0.0.1:5173).

## 6. Compiler et tester les contrats Solidity

```bash
cd contracts
npm install
npx hardhat compile
npx hardhat test
```

Les contrats fournis sont des exemples de démarrage, non audités pour la production. Les exemples ERC-20 et ERC-721 utilisent OpenZeppelin.

## 7. Répartition suggérée de l'équipe

- **Membre 1** : `core/`, `network/`, `blockchain/`
- **Membre 2** : `consensus/`
- **Membre 3** : `contracts/`, `app/web3_client.py`, `frontend_react/`
- **Membre 4** : `experiments/`, `dashboard_dash/`, `report/`

Gardez `core/interfaces.py` stable. Discutez collectivement de toute modification avant de la fusionner.

## 8. Premier jalon

1. Démarrer Besu avec Docker.
2. Démarrer l'API FastAPI.
3. Ouvrir `/blockchain/status` et vérifier que `connected` vaut `true`.
4. Compiler les contrats.
5. Compléter ensuite la politique adaptative et connecter une transaction à un contrat.

## Rappels de sécurité

- Ne jamais envoyer le fichier `.env`, des clés privées ou des phrases de récupération sur Git.
- Utiliser uniquement des comptes locaux temporaires pour les tests.
- Ne pas utiliser le nœud de démonstration pour de vrais actifs ou en production.
- Conserver les grandes quantités de données brutes des capteurs hors blockchain ; inscrire uniquement les informations, décisions ou empreintes nécessaires.
