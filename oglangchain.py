#!/Users/basyal/Desktop/projects/PythonProject/.venv/bin/python3from langchain_core.output_parsers.json import SimpleJsonOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama

prompt = PromptTemplate.from_template(
    "In JSON format, give me a list of {topic} and their"
    "corresponding names in French, Spanish and in a"
    "Cat Language."
)
model = ChatOllama(model="llama3.2:3b")
chain = prompt | model | SimpleJsonOutputParser()

print("⛓️ Running LangChain processing...")
topic = "colors"
print(f"🎨 Getting translations for: {topic}...")
result = chain.invoke({"topic":topic})

print("\n" + "✨" * 30)
print(f"📦 RESULTS IN JSON: \n{result}")
print("✨" * 30)