



def generate_recipe_steps(ingredients_list):
    """
    Generate detailed, beginner-friendly Indian cooking steps
    with timings, heat levels, and tips.
    """

    steps = []

    # -------------------------------
    # STEP 1: Preparation
    # -------------------------------
    steps.append(
        "Preparation (10 minutes):\n"
        "- Wash all vegetables thoroughly.\n"
        "- Peel and chop vegetables into medium-sized pieces.\n"
        "- Measure all spices and keep them ready before cooking."
    )

    # -------------------------------
    # STEP 2: Heating Oil
    # -------------------------------
    if "oil" in ingredients_list or "ghee" in ingredients_list:
        steps.append(
            "Heating the pan (2 minutes):\n"
            "- Place a pan or kadhai on medium flame.\n"
            "- Add 2 tablespoons of oil or ghee and let it heat."
        )
    else:
        steps.append(
            "Heating the pan (2 minutes):\n"
            "- Place a pan on medium flame and let it heat."
        )

    # -------------------------------
    # STEP 3: Tempering (Spices)
    # -------------------------------
    tempering = [
        i for i in ingredients_list
        if i in ["cumin", "mustard", "bay leaf", "cloves", "cinnamon"]
    ]

    if tempering:
        steps.append(
            "Tempering spices (1 minute):\n"
            f"- Add {', '.join(tempering)} to hot oil.\n"
            "- Let the spices crackle. Do not burn them."
        )

    # -------------------------------
    # STEP 4: Aromatics
    # -------------------------------
    aromatics = [
        i for i in ingredients_list
        if i in ["onion", "garlic", "ginger", "green chili"]
    ]

    if aromatics:
        steps.append(
            "Cooking aromatics (5–7 minutes):\n"
            f"- Add {', '.join(aromatics)}.\n"
            "- Sauté on medium flame until onions turn light golden.\n"
            "- Stir continuously to avoid burning."
        )

    # -------------------------------
    # STEP 5: Main Ingredients
    # -------------------------------
    main_items = [
        i for i in ingredients_list
        if i not in tempering + aromatics
        and i not in ["salt", "oil", "water"]
        and "powder" not in i
        and "masala" not in i
    ]

    if main_items:
        steps.append(
            "Adding main ingredients (8–10 minutes):\n"
            f"- Add {', '.join(main_items)} to the pan.\n"
            "- Mix gently so ingredients do not break.\n"
            "- Cook on medium flame for 5 minutes."
        )

    # -------------------------------
    # STEP 6: Spices & Seasoning
    # -------------------------------
    spices = [
        i for i in ingredients_list
        if "powder" in i or "masala" in i or i == "turmeric"
    ]

    steps.append(
        "Adding spices (2 minutes):\n"
        f"- Add salt to taste{' and ' + ', '.join(spices) if spices else ''}.\n"
        "- Mix well so spices coat all ingredients evenly."
    )

    # -------------------------------
    # STEP 7: Cooking
    # -------------------------------
    steps.append(
        "Final cooking (10–15 minutes):\n"
        "- Lower the flame and cover the pan.\n"
        "- Cook until vegetables are soft and well-cooked.\n"
        "- Stir occasionally to prevent sticking."
    )

    # -------------------------------
    # STEP 8: Finishing Touch
    # -------------------------------
    steps.append(
        "Finishing & serving (2 minutes):\n"
        "- Turn off the flame.\n"
        "- Garnish with fresh coriander if available.\n"
        "- Serve hot with roti, rice, or paratha."
    )

    # -------------------------------
    # Beginner Tips
    # -------------------------------
    steps.append(
        "👶 Beginner Tips:\n"
        "- Always cook on medium flame unless mentioned otherwise.\n"
        "- If food sticks, sprinkle a little water and stir.\n"
        "- Taste before serving and adjust salt or spices.\n"
        "- Take your time — good food cannot be rushed!"
    )

    return steps

