import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

# Load environment variables
load_dotenv()

# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    api_key=os.getenv("GOOGLE_API_KEY")
)

# Define a Prompt Template
template = "Explain the concept of {concept} in {language} in a simple and concise way."
prompt = PromptTemplate(
    input_variables=["concept", "language"],
    template=template
)

# Create the chain
chain = LLMChain(llm=llm, prompt=prompt)

def generate_explanation(concept: str, language: str):
    return chain.run({"concept": concept, "language": language})
