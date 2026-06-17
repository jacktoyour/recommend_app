from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
class RecommendRequest(BaseModel):
    goal: str
    level: str
    place: str
    days: int

@app.get("/")
def home():
    return {"message": "FastAPI backend is running"}

@app.post("/recommend")
def recommend(data: RecommendRequest):
    if data.goal == "다이어트":
        routine = ["유산소 30분", "스쿼트 3세트", "플랭크 3세트"]
    elif data.goal == "근육 증가":
        routine = ["푸쉬업 4세트", "스쿼트 4세트", "덤벨 운동 3세트"]
    else:
        routine = ["가벼운 조깅", "전신 스트레칭", "코어 운동"]

    return {
        "goal": data.goal,
        "level": data.level,
        "place": data.place,
        "days": data.days,
        "routine": routine,
        "reason": f"{data.goal} 목적과 {data.level} 수준에 맞춘 운동 루틴입니다.",
        "tip": "무리하지 말고 운동 전후 스트레칭을 꼭 하세요."
    }
