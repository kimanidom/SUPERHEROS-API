from flask import Blueprint, jsonify, request
from app.models import Hero, Power, HeroPower
from app import db

api = Blueprint("api", __name__)

# GET /heroes
@api.route("/heroes")
def get_heroes():
    heroes = Hero.query.all()
    return jsonify([hero.to_dict(only=("id", "name", "super_name")) for hero in heroes])


# GET /heroes/<id>
@api.route("/heroes/<int:id>")
def get_hero(id):
    hero = Hero.query.get(id)
    if not hero:
        return jsonify({"error": "Hero not found"}), 404

    return jsonify(
        hero.to_dict(
            include={
                "hero_powers": {
                    "include": {
                        "power": {
                            "only": ("id", "name", "description")
                        }
                    }
                }
            }
        )
    )


# GET /powers
@api.route("/powers")
def get_powers():
    powers = Power.query.all()
    return jsonify([p.to_dict() for p in powers])


# GET /powers/<id>
@api.route("/powers/<int:id>")
def get_power(id):
    power = Power.query.get(id)
    if not power:
        return jsonify({"error": "Power not found"}), 404
    return jsonify(power.to_dict())


# PATCH /powers/<id>
@api.route("/powers/<int:id>", methods=["PATCH"])
def update_power(id):
    power = Power.query.get(id)
    if not power:
        return jsonify({"error": "Power not found"}), 404

    try:
        power.description = request.json.get("description")
        db.session.commit()
        return jsonify(power.to_dict())
    except Exception as e:
        db.session.rollback()
        return jsonify({"errors": [str(e)]}), 422


# POST /hero_powers
@api.route("/hero_powers", methods=["POST"])
def create_hero_power():
    data = request.json

    try:
        hero_power = HeroPower(
            strength=data["strength"],
            hero_id=data["hero_id"],
            power_id=data["power_id"]
        )
        db.session.add(hero_power)
        db.session.commit()

        return jsonify(hero_power.to_dict(include=("hero", "power"))), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"errors": [str(e)]}), 422
