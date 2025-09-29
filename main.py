from dotenv import load_dotenv
import os
from langchain_google_vertexai import VertexAI


# Load environment variables
load_dotenv()
llm = VertexAI(model_name="code-bison@latest", max_output_tokens=2048)

prompt = "Suggest a query that will help me identify my most valuable customers, with an emphasis on recent sales:"
result = llm.invoke(prompt)
print(result)
