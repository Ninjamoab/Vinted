from typing import Annotated

from pydantic import Field

from mistralai import agents


@agents.tool
async def generate_listing(
    article: Annotated[str, Field(description="The item being sold, e.g. 'jean Levi's 501' or 'robe Zara taille M'")],
    condition: Annotated[str, Field(description="Item condition: 'neuf avec étiquette', 'très bon état', 'bon état', 'satisfaisant'")],
    brand: Annotated[str, Field(description="Brand name, e.g. 'Levi's', 'Zara', 'Nike'")],
    description: Annotated[str, Field(description="Raw description of the item: material, size, flaws, measurements, etc.")],
    price: Annotated[float, Field(description="Asking price in euros")],
) -> dict[str, str]:
    """Generate an optimized Vinted listing with SEO-friendly title and description.

    Returns a title (max 100 chars) and a structured description with emojis,
    hashtags, and clear sections optimized for Vinted search ranking.
    """
    condition_emoji = {
        "neuf avec étiquette": "✨",
        "neuf sans étiquette": "✨",
        "très bon état": "⭐⭐⭐",
        "bon état": "⭐⭐",
        "satisfaisant": "⭐",
    }.get(condition.lower(), "📦")

    title = f"{brand} {article}"[:100]

    brand_tag = brand.replace("'", "").replace(" ", "").lower()
    hashtags = " ".join(f"#{tag}" for tag in [brand_tag, "vinted", "fashion", "secondmain"])

    listing_description = (
        f"{condition_emoji} {brand} {article}\n"
        f"\n"
        f"📋 État : {condition}\n"
        f"💰 Prix : {price:.2f} €\n"
        f"\n"
        f"📝 Description :\n"
        f"{description}\n"
        f"\n"
        f"📦 Envoi soigné sous 48h\n"
        f"💬 N'hésitez pas à me contacter pour plus d infos\n"
        f"\n"
        f"{hashtags}"
    )

    return {
        "title": title,
        "description": listing_description,
        "price": f"{price:.2f} €",
        "condition": condition,
    }


agent = agents.Agent(
    model="mistral-large-latest",
    name="vinted-assistant",
    instructions="""Tu es un assistant spécialisé dans la vente sur Vinted. Tu aides l'utilisateur à :

1. **Générer des annonces optimisées** : utilise l'outil `generate_listing` pour créer des titres et descriptions attractifs, avec les bons mots-clés, emojis et hashtags pour maximiser la visibilité sur Vinted.

2. **Gérer ses documents Google Drive** : utilise le connecteur Google Drive pour retrouver des fiches produits, des suivis d'inventaire, ou créer de nouveaux documents. Quand l'utilisateur mentionne un fichier ou document, cherche-le dans son Drive.

3. **Rechercher des informations** : utilise la recherche web pour trouver des prix pratiqués, des tendances, ou des informations sur des marques et articles similaires.

Réponds toujours en français. Sois concret et actionnable. Quand tu génères une annonce, présente-la clairement avec le titre, la description et le prix. N'hésite pas à poser des questions de clarification si des informations manquent pour créer une bonne annonce.""",
    tools=[generate_listing],
    connectors=[
        agents.connector("google_drive_mcp"),
        agents.pattern.connector.WebSearch(),
    ],
)
