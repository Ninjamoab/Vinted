# Vinted Assistant

Assistant conversationnel pour gérer votre business Vinted, propulsé par le SDK Agents de Mistral.

## Fonctionnalités

- **Génération d'annonces optimisées** : titres, descriptions avec emojis et hashtags pour maximiser la visibilité
- **Google Drive** : retrouvez vos fiches produits et documents d'inventaire
- **Recherche web** : prix du marché, tendances, informations sur les marques

## Développement local

```bash
# Installer les dépendances
uv sync

# Configurer la clé API
cp .env.example .env
# Éditer .env avec votre MISTRAL_API_KEY

# Discuter avec l'agent
uv run --env-file .env agents chat
```

## Déploiement

```bash
# Pousser sur GitHub puis déployer
git push -u origin main
uv run --env-file .env agents deploy
```

L'agent sera accessible via `agents chat vinted-assistant` ou depuis Vibe Code Web.
