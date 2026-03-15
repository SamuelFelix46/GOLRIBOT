# GOLRIVER Twitch Bot

Ce bot Twitch utilise **TwitchIO** et **Ollama** pour répondre automatiquement aux messages des viewers via un modèle AI (Gemma 3).

---

## Prérequis

- Python 3.10+  
- pip  
- Compte Twitch et token OAuth  
- Compte Ollama avec un modèle installé (ex: `gemma3:12b`)  
- Fichier `.env` pour stocker les clés

---

## Installation

### Cloner le dépôt et aller dans le dossier :
```bash
git clone <votre-repo>
cd <nom-du-dossier>
```
---
### Créer et activer l'environnement virtuel :
```bash
python -m venv venv
venv\Scripts\activate
```
---

### Installer les dépendances Python :
```bash
pip install twitchio python-dotenv ollama
```
---
### Configuration Twitch

Créez une application sur Twitch Developer Console

Copiez le Client ID et **Client Secret**

Générer un token OAuth via Twitch Token Generator
 avec les scopes : chat:read et chat:edit
----
### Configuration Ollama

## Installer Ollama depuis https://ollama.com

### Lancer le serveur Ollama :

```bash
ollama serve
```
### Vérifier les modèles disponibles :
```bash
ollama list
```
### Installer le modèle si nécessaire :
```bash
ollama pull gemma3:12b
```
Fichier .env
---
### Créer un fichier .env à la racine du projet avec :
```bash
TWITCH_TOKEN=oauth:xxxxxxxxxxxxxxxxxxxx
TWITCH_CHANNEL=NomDuCanalTwitch
BOT_NICK=NomDuBot
OLLAMA_MODEL=gemma3:12b
```
#### TWITCH_TOKEN : token OAuth du bot

#### TWITCH_CHANNEL : nom du canal Twitch

#### BOT_NICK : nom du bot (pour ignorer ses propres messages)

#### OLLAMA_MODEL : modèle AI à utiliser
---

### Lancer le bot
```bash
python bot.py
```
Le bot affichera ses informations dans la console et commencera à répondre aux messages sur Twitch.

Commandes du bot

**!ping** → Vérifie que le bot est en ligne

**!stats** → Affiche les stats du bot (messages lus, réponses, ignorés)


