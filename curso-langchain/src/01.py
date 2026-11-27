from decouple import config
from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda

OPENAI_API_KEY = config("OPENAI_API_KEY")


def upper_case(text: str) -> str:
    return text.upper()


prompt = ChatPromptTemplate.from_template("Explique em duas frases o assunto {assunto}")

model = init_chat_model(
    model="gpt-4o-mini",
    model_provider="openai",
    api_key=OPENAI_API_KEY,
)

parser = StrOutputParser()

upper_case_lambda = RunnableLambda(upper_case)

pipeline = prompt | model | parser | upper_case_lambda


result = pipeline.invoke({"assunto": "python"})

print(result)
