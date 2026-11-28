from normalizer import normalize_question
from matcher import match_question
from loader import load_data

print(
    "Xin chào! Mình là chatbot hỗ trợ khách hàng của cửa hàng trực tuyến(bản demo). " 
    "Bạn muốn tìm hiểu sản phẩm, giá bán, đặt hàng, vận chuyển hay chính sách đổi trả?"
)
data = load_data()
while True:
    user_input = input("Hỏi chatbot: ")
    normalized_input = normalize_question(user_input)
    response = match_question(normalized_input, responses=data)
    print(response)