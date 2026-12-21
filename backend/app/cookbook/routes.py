from flask import Blueprint, request, jsonify, g
from app.core.security import require_auth
from app.cookbook import services

cookbook_bp = Blueprint("cookbook", __name__)


@cookbook_bp.route("/recipes", methods=["GET"])
@require_auth
def get_recipes():
    recipes = services.list_user_recipes(g.user_id)
    return jsonify([r.to_dict() for r in recipes]), 200


@cookbook_bp.route("/recipes/<int:recipe_id>", methods=["GET"])
@require_auth
def get_recipe(recipe_id):
    recipe = services.get_user_recipe(recipe_id, g.user_id)
    if not recipe:
        return jsonify({"error": "Recipe not found"}), 404
    return jsonify(recipe.to_dict()), 200


@cookbook_bp.route("/recipes", methods=["POST"])
@require_auth
def create_recipe():
    data = request.get_json() or {}
    title = (data.get("title") or "").strip()
    if not title:
        return jsonify({"error": "Title is required"}), 400
    if not isinstance(data.get("ingredients", []), list):
        return jsonify({"error": "Ingredients must be a list"}), 400

    recipe = services.create_user_recipe(g.user_id, data)
    return jsonify(recipe.to_dict()), 201


@cookbook_bp.route("/recipes/<int:recipe_id>", methods=["PUT", "PATCH"])
@require_auth
def update_recipe(recipe_id):
    recipe = services.get_user_recipe(recipe_id, g.user_id)
    if not recipe:
        return jsonify({"error": "Recipe not found"}), 404

    data = request.get_json() or {}
    if "title" in data and not (data.get("title") or "").strip():
        return jsonify({"error": "Title cannot be empty"}), 400
    if "ingredients" in data and not isinstance(data["ingredients"], list):
        return jsonify({"error": "Ingredients must be a list"}), 400

    updated = services.update_user_recipe(recipe, data)
    return jsonify(updated.to_dict()), 200


@cookbook_bp.route("/recipes/<int:recipe_id>", methods=["DELETE"])
@require_auth
def delete_recipe(recipe_id):
    recipe = services.get_user_recipe(recipe_id, g.user_id)
    if not recipe:
        return jsonify({"error": "Recipe not found"}), 404

    services.delete_user_recipe(recipe)
    return jsonify({"message": "Recipe deleted"}), 200
