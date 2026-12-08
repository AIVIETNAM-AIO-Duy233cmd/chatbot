from normalizer import normalize_question
from matcher import match_question
from loader import load_data
from fastapi import FastAPI

app = FastAPI()

@app.get("/chatbot")
def hello():
    return {"message": "Xin chào! Mình là chatbot hỗ trợ khách hàng. " 
        "Bạn muốn tìm hiểu sản phẩm, giá bán, đặt hàng, vận chuyển hay chính sách đổi trả?"}

@app.post("/chatbot")
def chat(user_input:str):
    data = load_data()
    normalized_input = normalize_question(user_input)
    response = match_question(normalized_input, data)
    return response

