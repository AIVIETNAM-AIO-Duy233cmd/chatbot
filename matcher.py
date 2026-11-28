def match_question(question, responses):
    for item in responses:
        if question in item["keywords"]:
            return item["response"]

    return "Xin lỗi, mình chưa nhận diện được câu hỏi này. Bạn có thể hỏi rõ hơn, chẳng hạn: \"Cách đặt hàng?\", \"Phí ship bao nhiêu?\", \"Kiểm tra đơn hàng ở đâu?\" hoặc \"Chính sách đổi trả thế nào?\"."