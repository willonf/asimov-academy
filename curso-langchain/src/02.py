from decouple import config
from dotenv import load_dotenv

load_dotenv()
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain_tavily import TavilySearch

# OPENAI_API_KEY = config("OPENAI_API_KEY")
# TAVILY_API_KEY = config("TAVILY_API_KEY")

model = init_chat_model(
    model="openai:gpt-4o-mini",
    # api_key=OPENAI_API_KEY,
)

asimov_agent = create_agent(
    model=model,
    system_prompt="Você é um assistente que responde perguntas sobre o que você sabe. Se não souber, dica educadamente que não sabe a resposta.",
    tools=[TavilySearch()]
)
#
# question1 = "Qual é a capital do Camarões?"
#
# answer1 = asimov_agent.invoke({
#     "messages": [
#         {"role": "user", "content": question1},
#     ]
# })
#
# print(answer1["messages"][-1].text)
#
# question2 = "Qual é a temperatura atual de Manaus?"
#
# answer2 = asimov_agent.invoke({
#     "messages": [
#         {"role": "user", "content": question2},
#     ]
# })
#
# print(answer2["messages"][-1].text)
