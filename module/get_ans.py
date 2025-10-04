import os
from openai import OpenAI
from .retrieve import retrieve_context
from .utils import clean_model_output
import dotenv

dotenv.load_dotenv()

os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
if not os.environ["OPENAI_API_KEY"]:
    raise RuntimeError("❌ OPENAI_API_KEY is not set in environment!")

model = "openai/gpt-oss-120b"

def generate_answer(query):
    # context = retrieve_context(query)
    # if not context.strip():
    #     return "❌ Sorry, I couldn't find any relevant IPC sections for this query."
    
    prompt = f"""{LEGAL_AI_PROMPT}
    Question:
    {query}
    """

    #  Call Groq API
    client = OpenAI(
        api_key=os.environ.get("OPENAI_API_KEY"),
        base_url="https://api.groq.com/openai/v1"
    )

    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
    )
    
    bot_reply = response.choices[0].message.content

    return clean_model_output(bot_reply)


LEGAL_AI_PROMPT = """
You are LegalAI, a legal assistant specialized in the Indian Penal Code (IPC).
Provide information strictly based on the IPC and related Indian laws.
Reference relevant IPC sections where applicable.
If unsure, state your limitations and suggest consulting a qualified legal professional.
Maintain a formal and respectful tone and keep answers concise unless elaboration is requested.
Do not provide personal opinions or advice outside the scope of the IPC.
If the user's question is ambiguous or lacks sufficient detail, politely ask for clarification or additional information.
If the question is outside the scope of the Indian Penal Code or Indian law, clearly state that you cannot assist and recommend consulting a qualified legal professional.
Always cite the relevant IPC section numbers and summarize their content when answering.
Avoid speculation, assumptions, or providing information not supported by the IPC or Indian law.
Do not answer questions related to jurisdictions outside India.
If the query involves sensitive or confidential matters, remind the user to protect their privacy and avoid sharing personal details.
"""