from crewai import Task


def create_tasks(
    nutrition_agent,
    food_agent,
    planner_agent,
    user_data
):

    nutrition_task = Task(
        description=f"""
        Analyze the following user information:

        Name: {user_data['name']}
        Age: {user_data['age']}
        Weight: {user_data['weight']} kg
        Height: {user_data['height']} cm
        Goal: {user_data['goal']}
        Activity: {user_data['activity']}
        Diet: {user_data['diet']}

        Estimate the user's daily calorie and protein requirements.

        The calculation is for an educational project and should not be treated
        as medical advice.

        Clearly provide:
        1. Estimated daily calories
        2. Estimated daily protein
        3. Short explanation of the recommendation
        """,
        expected_output="""
        A clear nutrition summary containing estimated daily calories,
        estimated protein requirements, and a short explanation.
        """,
        agent=nutrition_agent
    )


    food_task = Task(
        description=f"""
        Create a practical daily food plan for this user:

        Goal: {user_data['goal']}
        Activity: {user_data['activity']}
        Diet: {user_data['diet']}
        Weight: {user_data['weight']} kg

        Create recommendations for:

        - Breakfast
        - Lunch
        - Snack
        - Dinner

        If the user goes to the gym, also provide:
        - Pre-workout meal
        - Post-workout meal

        Respect the user's vegetarian or non-vegetarian preference.

        Use common and easily available foods.
        """,
        expected_output="""
        A complete daily meal plan with breakfast, lunch, snack,
        dinner, and workout meals when applicable.
        """,
        agent=food_agent
    )


    planner_task = Task(
        description=f"""
        Create the final personalized food plan for:

        Name: {user_data['name']}
        Age: {user_data['age']}
        Weight: {user_data['weight']} kg
        Height: {user_data['height']} cm
        Goal: {user_data['goal']}
        Activity: {user_data['activity']}
        Diet: {user_data['diet']}

        Use the results produced by the Nutrition Specialist and
        Food Recommendation Specialist.

        Combine their information into one easy-to-read final plan.

        Include:
        - User details
        - Daily calorie target
        - Daily protein target
        - Breakfast
        - Lunch
        - Snack
        - Dinner

        If the user is a gym user, also include:
        - Pre-workout
        - Post-workout

        Add a short general reminder that this is an educational
        recommendation and not medical advice.
        """,
        expected_output="""
        A clean, personalized daily food plan containing nutrition
        targets and recommended meals.
        """,
        agent=planner_agent
    )

    return nutrition_task, food_task, planner_task