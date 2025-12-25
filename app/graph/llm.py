from groq import Groq
import os
from dotenv import load_dotenv,find_dotenv
load_dotenv()

class Groq_Client:
    
    def __init__(self):
        self.model = "llama-3.3-70b-versatile"
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        
    def invoke(self,prompt : str):
        resp = self.client.chat.completions.create(
            model = self.model,
            messages = [{
                "role" : "user",
                "content" : prompt
            }],
            temperature = 0.7,
            max_tokens = 2048
        )
        return resp.choices[0].message.content
            

llm = Groq_Client()
    