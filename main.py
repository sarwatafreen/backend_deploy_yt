######################################?????????????????????????##############################3
from agents import Agent,Runner,OpenAIChatCompletionsModel
from openai import AsyncOpenAI
from dotenv import load_dotenv
import os
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


client = AsyncOpenAI(
    api_key=GEMINI_API_KEY,  # variable without quotes
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)


# client= AsyncOpenAI(
#     api_key="GEMINI_API_KEY",
#     base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
# )

model = OpenAIChatCompletionsModel(
    openai_client=client,
    model="gemini-2.0-flash"
)
main_agent = Agent(
    name= "Python Assistant",
    instructions="you are pyhton assitant always respond about python."
)
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/")
# def read_root():
#     return{"message": "hello from sarwat afreen"}
def read_root():
    return {"message": "hello from sarwat afreen"}
# class chatMessage(BaseMoodel):
#     message: str
# @app.post("/chat")
class chatMessage(BaseModel):
    message: str
@app.post("/chat")
async def main(req:chatMessage):
    result = await Runner.run(
# async def main(req:messageMessage):
    # result = awaitRunner . run(
        main.agent,
        req.message
    )
    return {"response": result.final_output}
################################////////////////////#################
# result = Runner.run_sync(
#     main_agent,
#     "helo"
# )
# print(result.final_output)
################################??????###################


# def main():
#     print("Hello from bk-python!")


# if __name__ == "__main__":
#     main()
###############################?//////////////////////////########


