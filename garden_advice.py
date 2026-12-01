"""Garden advice program: gives gardening tips based on season and plant type."""

# Advice for each season
SEASON_ADVICE = {
    "summer": "Water your plants regularly and provide some shade.",
    "winter": "Protect your plants from frost with covers.",
    "spring": "Prepare your soil with compost and start planting.",
    "autumn": "Rake fallen leaves and plant spring bulbs.",
}

# Advice for each plant type
PLANT_ADVICE = {
    "flower": "Use fertiliser to encourage blooms.",
    "vegetable": "Keep an eye out for pests!",
    "herb": "Trim regularly to encourage new growth.",
}

# Plants that thrive in each season
SEASON_PLANTS = {
    "summer": ["sunflowers", "tomatoes", "basil"],
    "winter": ["kale", "pansies", "garlic"],
    "spring": ["tulips", "peas", "lettuce"],
    "autumn": ["chrysanthemums", "carrots", "spinach"],
}


def get_user_input(prompt):
    """Ask the user a question and return a cleaned, lowercase answer."""
    return input(prompt).strip().lower()


def get_season_advice(season):
    """Return advice for the given season."""
    return SEASON_ADVICE.get(season, "No advice for this season.")


def get_plant_advice(plant_type):
    """Return advice for the given plant type."""
    return PLANT_ADVICE.get(plant_type, "No advice for this type of plant.")


def recommend_plants(season):
    """Return a sentence recommending plants for the given season."""
    plants = SEASON_PLANTS.get(season)
    if not plants:
        return "No plant recommendations for this season."
    return "Plants that thrive in " + season + ": " + ", ".join(plants) + "."


def main():
    """Collect user input and print the gardening advice."""
    season = get_user_input("Enter the season (spring, summer, autumn, winter): ")
    plant_type = get_user_input("Enter the plant type (flower, vegetable, herb): ")

    print(get_season_advice(season))
    print(get_plant_advice(plant_type))
    print(recommend_plants(season))


if __name__ == "__main__":
    main()
