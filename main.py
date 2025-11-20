import google.generativeai as genai
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

class ResumeQuery(BaseModel):
    resume:str
    message: str


@app.get("/favicon.ico")
async def favicon():
    return {}


@app.get("/")
async def home():
    return {"message": "AI Resume Chatbot Backend is running!"}


@app.post("/chat")
async def chat(data: ResumeQuery):
    # user_input = data.message[:100]
    prompt = f"Here is my resume:\n{data.resume}\n\nQuestion: {data.message}\nPlease analyze and give feedback."


    model = genai.GenerativeModel("gemini-2.5-flash")

    response = model.generate_content(prompt)

    return {"reply": response.text}

















# from fastapi import FastAPI
# from pydantic import BaseModel
# from fastapi.middleware.cors import CORSMiddleware
# from openai import OpenAI  
# from dotenv import load_dotenv
# import os

# load_dotenv()

# app = FastAPI()

# # Allow Next.js frontend to connect
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],  # For dev only — restrict in production
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# # ✅ Initialize OpenAI client
# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# # Define the expected request body
# class Message(BaseModel):
#     message: str

# @app.post("/chat")
# async def chat(msg: Message):
#     user_input = msg.message[:100]

#     # ✅ Use new OpenAI client syntax
#     response = client.chat.completions.create(
#         model="gpt-3.5-turbo",
#         messages=[
#             {"role": "system", "content": "You are an AI Resume Assistant."},
#             {"role": "user", "content": user_input},
#         ],

#             max_tokens=100,  # ✅ limits the length of the reply
#             temperature=0.5,    # keep responses focused


#     )

#     # ✅ Extract reply from response
#     reply = response.choices[0].message.content
#     return {"reply": reply}
