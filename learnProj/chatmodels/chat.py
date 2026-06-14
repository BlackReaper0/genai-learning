from dotenv import load_dotenv
#from langchain.chat_models import init_chat_model
from langchain_groq import ChatGroq

load_dotenv()

model = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0,
    max_tokens=20
)


# model = init_chat_model(
#     "llama-3.1-8b-instant",
#     model_provider="groq"
# )

response = model.invoke("Write a poem")
print(response.content)