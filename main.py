from crewai import Crew, Process

from agents import create_agents
from tasks import create_tasks


print("=" * 60)
print("       SMART FOOD SUGGESTION SYSTEM")
print("              POWERED BY CREWAI")
print("=" * 60)


# Get user information
name = input("Enter your name: ")
age = int(input("Enter your age: "))
weight = float(input("Enter your weight (kg): "))
height = float(input("Enter your height (cm): "))


# Goal selection
print("\nSelect your goal:")
print("1. Muscle Gain")
print("2. Weight Loss")
print("3. Weight Maintenance")
print("4. Healthy Eating")

goal_choice = input("Enter your choice (1-4): ")

goals = {
    "1": "Muscle Gain",
    "2": "Weight Loss",
    "3": "Weight Maintenance",
    "4": "Healthy Eating"
}

goal = goals.get(goal_choice, "Healthy Eating")


# Activity selection
print("\nSelect your activity:")
print("1. Gym")
print("2. Light Activity")
print("3. Mostly Sedentary")

activity_choice = input("Enter your choice (1-3): ")

activities = {
    "1": "Gym",
    "2": "Light Activity",
    "3": "Mostly Sedentary"
}

activity = activities.get(activity_choice, "Light Activity")


# Diet selection
print("\nSelect your diet:")
print("1. Vegetarian")
print("2. Non-Vegetarian")

diet_choice = input("Enter your choice (1-2): ")

diets = {
    "1": "Vegetarian",
    "2": "Non-Vegetarian"
}

diet = diets.get(diet_choice, "Vegetarian")


# Store user information
user_data = {
    "name": name,
    "age": age,
    "weight": weight,
    "height": height,
    "goal": goal,
    "activity": activity,
    "diet": diet
}


# Create AI agents
print("\nCreating AI agents...")

nutrition_agent, food_agent, planner_agent = create_agents()


# Create tasks
nutrition_task, food_task, planner_task = create_tasks(
    nutrition_agent,
    food_agent,
    planner_agent,
    user_data
)


# Create the Crew
food_crew = Crew(
    agents=[
        nutrition_agent,
        food_agent,
        planner_agent
    ],
    tasks=[
        nutrition_task,
        food_task,
        planner_task
    ],
    process=Process.sequential,
    verbose=True
)


# Start CrewAI
print("\n" + "=" * 60)
print("              AI CREW STARTED")
print("=" * 60)

result = food_crew.kickoff()


# Display final result
print("\n" + "=" * 60)
print("             YOUR SMART FOOD PLAN")
print("=" * 60)

print(result)

print("\n" + "=" * 60)
print("              FOOD PLAN COMPLETE")
print("=" * 60)