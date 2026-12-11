fallback = "Xin lỗi, mình chưa nhận diện được câu hỏi này. Bạn có thể hỏi rõ hơn, chẳng hạn: \"Cách đặt hàng?\", \"Chương trình khuyến mãi?\", \"Kiểm tra đơn hàng ở đâu?\" hoặc \"Chính sách đổi trả thế nào?\"."

def match_question(question, data):
    for item in data:
        if question in item["keywords"]:
            reply = item["response"]
            if isinstance(reply, list):
                reply = " ".join(reply)
            return reply

    words = question.split()
    for size in range(len(words), 0, -1):          
        for start in range(len(words) - size + 1):  
            phrase = " ".join(words[start:start + size])
            for item in data:
                reply = item["response"]
                if isinstance(reply, list):
                    reply = " ".join(reply)
                if phrase in item["keywords"]:
                    return reply
    return fallback