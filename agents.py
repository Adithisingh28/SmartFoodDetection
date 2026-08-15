from crewai import Agent, LLM


llm = LLM(
    model="ollama/llama3.2",
    base_url="http://localhost:11434"
)


def create_agents():

    nutrition_agent = Agent(
        role="Nutrition Specialist",
        goal="Analyze the user's information and provide suitable nutrition recommendations.",
        backstory="You are a nutrition specialist who provides simple and educational nutrition recommendations.",
        llm=llm,
        verbose=True
    )

    food_agent = Agent(
        role="Food Recommendation Specialist",
        goal="Create suitable meal recommendations based on the user's goal and diet.",
        backstory="You are a food planning specialist who creates practical meal recommendations.",
        llm=llm,
        verbose=True
    )

    planner_agent = Agent(
        role="Personal Food Plan Manager",
        goal="Combine the nutrition and food recommendations into one personalized daily food plan.",
        backstory="You are a food plan manager who creates a clear final food plan.",
        llm=llm,
        verbose=True
    )

    return nutrition_agent, food_agent, planner_agent