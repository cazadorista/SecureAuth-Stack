from app.core.db import db
from app.cookbook.models import Recipe


def list_user_recipes(owner_id: str) -> list[Recipe]:
    return (
        Recipe.query.filter_by(owner_id=owner_id)
        .order_by(Recipe.created_at.desc())
        .all()
    )


def get_user_recipe(recipe_id: int, owner_id: str) -> Recipe | None:
    return Recipe.query.filter_by(id=recipe_id, owner_id=owner_id).first()


def create_user_recipe(owner_id: str, data: dict) -> Recipe:
    recipe = Recipe(
        title=data["title"].strip(),
        description=data.get("description", ""),
        ingredients=data.get("ingredients", []),
        instructions=data.get("instructions", ""),
        owner_id=owner_id,
    )
    db.session.add(recipe)
    db.session.commit()
    return recipe


def update_user_recipe(recipe: Recipe, data: dict) -> Recipe:
    if "title" in data:
        recipe.title = data["title"].strip()
    if "description" in data:
        recipe.description = data["description"]
    if "ingredients" in data:
        recipe.ingredients = data["ingredients"]
    if "instructions" in data:
        recipe.instructions = data["instructions"]

    db.session.commit()
    return recipe


def delete_user_recipe(recipe: Recipe) -> None:
    db.session.delete(recipe)
    db.session.commit()
