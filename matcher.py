def match_question(question, data):
    for item in data:
        if question in item["patterns"]:
            return item["response"]

    return "Xin lỗi, tôi chưa hiểu câu hỏi của bạn."