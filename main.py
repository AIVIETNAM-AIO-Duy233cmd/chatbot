from normalizer import normalize_question

print(
    "Xin chào! Mình là chatbot hỗ trợ khách hàng của cửa hàng trực tuyến(bản demo). " 
    "Bạn muốn tìm hiểu sản phẩm, giá bán, đặt hàng, vận chuyển hay chính sách đổi trả?"
)
while True:
    user_input = input("Hỏi chatbot: ")
    normalized_input = normalize_question(user_input)
    if normalized_input in ["thoát", "exit", "quit"]:
        print("Cảm ơn bạn đã sử dụng chatbot!")
        break
    if not normalized_input:
        print("Chatbot: Vui lòng nhập câu hỏi.")
        continue
    if normalized_input in [
            "cách đặt hàng",
            "đặt hàng thế nào",
            "hướng dẫn đặt hàng",
            "mua hàng như thế nào",
            "làm sao đặt hàng",
            "đặt mua",
            "tạo đơn hàng",
            "đặt đơn mới",
            "đặt hàng ở đâu",
            "làm thế nào để mua",
            "cách mua hàng",
            "thêm vào giỏ hàng",
            "cách chốt đơn"
        ]:
        print(
            "Bạn chọn sản phẩm và phân loại phù hợp, thêm vào giỏ hàng, kiểm tra số lượng rồi chuyển sang thanh toán. " 
            "Tiếp theo, nhập địa chỉ nhận hàng, chọn phương thức vận chuyển và thanh toán được hỗ trợ, kiểm tra tổng tiền và xác nhận đơn. " 
            "Sau khi đặt thành công, hãy lưu mã đơn hàng để tiện tra cứu."
        )
    elif normalized_input in [
        "kiểm tra đơn hàng",
        "tra cứu đơn hàng",
        "đơn hàng đang ở đâu",
        "theo dõi đơn",
        "trạng thái đơn hàng",
        "kiểm tra đơn",
        "đơn của tôi đến đâu",
        "đơn hàng của tôi đến đâu",
        "theo dõi vận đơn",
        "mã vận đơn",
        "đơn đang ở đâu",
        "đơn đi đến đâu",
        "đơn đã giao chưa",
        "đơn đã đến đâu",
        "đơn hàng của tôi đâu rồi"
    ]:
        print(
            "Để theo dõi đơn hàng, bạn hãy đăng nhập vào tài khoản mua sắm và tìm mục Đơn hàng hoặc Lịch sử mua hàng. "
            "Chọn đơn cần xem để kiểm tra các trạng thái như đang xử lý, đang vận chuyển hoặc đã giao nếu hệ thống hiển thị. "
            "Chatbot demo không kết nối dữ liệu đơn hàng nên chưa thể tra cứu trực tiếp theo mã đơn."
        )
    elif normalized_input in [
        "hủy đơn hàng",
        "hủy đơn",
        "muốn hủy đơn",
        "hủy đặt hàng",
        "cancel order",
        "hủy đơn đã đặt",
        "cách hủy đơn",
        "hủy đơn mua",
        "không muốn nhận đơn"
    ]:
        print(
            "Bạn hãy mở chi tiết đơn hàng và tìm tùy chọn Hủy đơn nếu hệ thống còn cho phép. "
            "Kiểm tra trạng thái đơn và xác nhận yêu cầu hủy theo hướng dẫn, nếu không còn nút hủy, bạn nên liên hệ bộ phận hỗ trợ. "
            "Việc có hủy được hay không phụ thuộc trạng thái đơn hàng và chính sách của cửa hàng."
        )
    elif normalized_input in [
        "phương thức thanh toán",
        "thanh toán như thế nào",
        "thanh toán khi nhận hàng",
        "cod",
        "chuyển khoản",
        "thẻ ngân hàng",
        "ví điện tử",
        "cách thanh toán",
        "phương thức trả tiền",
        "hình thức thanh toán",
        "thanh toán online",
        "trả góp",
        "thanh toán bằng thẻ",
        "trả tiền khi nhận"
    ]:
        print(
            "Ở bước thanh toán, hệ thống sẽ hiển thị những phương thức cửa hàng thực sự hỗ trợ."
            "Tùy từng cửa hàng, các lựa chọn có thể gồm thanh toán khi nhận hàng (COD), chuyển khoản, thẻ ngân hàng hoặc ví điện tử. "
            "Bạn nên kiểm tra tổng tiền và chỉ thanh toán qua kênh chính thức được hiển thị trên website hoặc ứng dụng."
        )
    elif normalized_input in [
        "đổi trả",
        "trả hàng",
        "đổi sản phẩm",
        "đổi hàng",
        "chính sách đổi trả",
        "trả lại sản phẩm",
        "đổi size",
        "đổi màu",
        "hoàn hàng",
        "đổi trả hàng",
        "yêu cầu trả hàng",
        "được trả hàng không"
    ]:
        print(
            "Nếu muốn đổi hoặc trả sản phẩm, bạn hãy kiểm tra chính sách đổi trả chính thức của cửa hàng, bao gồm thời hạn yêu cầu, tình trạng sản phẩm và chứng từ cần có. "
            "Sau đó vào chi tiết đơn hàng để tìm chức năng yêu cầu đổi trả, hoặc liên hệ nhân viên hỗ trợ. "
            "Chatbot demo không tự quyết định sản phẩm có đủ điều kiện đổi trả."
        )
    elif normalized_input in [
        "hoàn tiền",
        "bao lâu hoàn tiền",
        "nhận lại tiền",
        "tiền hoàn",
        "refund",
        "trả lại tiền",
        "hoàn khoản tiền",
        "hoàn tiền chưa",
        "bao giờ có tiền hoàn",
        "bao lâu nhận tiền hoàn"
    ]:
        print(
            "Việc hoàn tiền thường được xem xét sau khi yêu cầu hủy, trả hàng hoặc khiếu nại được chấp nhận theo chính sách cửa hàng. "
            "Thời gian nhận tiền còn phụ thuộc phương thức thanh toán và bên xử lý thanh toán. "
            "Bạn hãy kiểm tra trạng thái yêu cầu trong tài khoản hoặc liên hệ hỗ trợ; chatbot demo không truy cập tiến độ hoàn tiền thực tế."
        )
    elif normalized_input in [
        "bảo hành",
        "bảo hành bao lâu",
        "chính sách bảo hành",
        "sửa chữa bảo hành",
        "thời hạn bảo hành",
        "có bảo hành không",
        "điều kiện bảo hành",
        "phiếu bảo hành",
        "bảo hành ở đâu",
        "hết hạn bảo hành"
    ]:
        print(
            "Để biết sản phẩm có được bảo hành hay không, bạn hãy xem mục thông tin bảo hành ở trang sản phẩm, hóa đơn hoặc phiếu bảo hành. "
            "Cần kiểm tra thời hạn, điều kiện áp dụng và nơi tiếp nhận bảo hành của cửa hàng hoặc nhà sản xuất. "
            "Chatbot demo không thể xác minh thời hạn bảo hành của một đơn hàng cụ thể."
        )
    elif normalized_input in [
        "tìm sản phẩm",
        "tìm hàng",
        "tư vấn sản phẩm",
        "giới thiệu sản phẩm",
        "có bán",
        "shop bán gì",
        "cửa hàng bán gì",
        "danh mục sản phẩm",
        "loại sản phẩm",
        "có mẫu nào",
        "tìm mua",
        "gợi ý sản phẩm"
    ]:
        print(
            "Để tìm sản phẩm, bạn có thể nhập tên, loại sản phẩm hoặc từ khóa vào ô tìm kiếm trên website hoặc ứng dụng. "
            "Nếu có bộ lọc, hãy chọn danh mục, khoảng giá và đặc điểm mong muốn. "
            "Chatbot demo này chưa có danh mục sản phẩm để tự đề xuất mẫu cụ thể."
        )
    elif normalized_input in [
        "giá sản phẩm",
        "giá bao nhiêu",
        "bao nhiêu tiền",
        "xem giá",
        "giá của",
        "giá mẫu này",
        "giá tiền",
        "báo giá",
        "giá bán",
        "mức giá",
        "giá con này",
        "giá sp",
        "giá chiếc này"
    ]:
        print(
            "Giá sản phẩm thường phụ thuộc vào mẫu, phiên bản và chương trình ưu đãi đang áp dụng. "
            "Bạn hãy mở trang chi tiết sản phẩm và chọn đúng phân loại để xem giá niêm yết tại thời điểm mua. "
            "Chatbot demo hiện chưa kết nối bảng giá thực tế nên không thể báo một con số chính xác."            
        )
    elif normalized_input in [
        "còn hàng",
        "hết hàng",
        "có sẵn không",
        "còn trong kho",
        "tồn kho",
        "kiểm tra tồn kho",
        "còn size",
        "còn màu",
        "hàng còn không",
        "sản phẩm còn không",
        "còn mẫu này không",
        "còn bán không"
    ]:
        print(
            "Bạn hãy mở trang sản phẩm và kiểm tra trạng thái còn hàng hoặc hết hàng sau khi chọn đúng màu sắc, kích cỡ hay phiên bản. "
            "Nếu trang không hiển thị thông tin tồn kho, hãy liên hệ bộ phận hỗ trợ của cửa hàng. "
            "Chatbot demo chưa truy cập được tồn kho theo thời gian thực."
        )
    elif normalized_input in [
        "khuyến mãi",
        "mã giảm giá",
        "mã ưu đãi",
        "voucher",
        "ưu đãi",
        "giảm giá",
        "săn sale",
        "sale",
        "flash sale",
        "giảm bao nhiêu",
        "chương trình giảm giá",
        "coupon",
        "mã freeship"
    ]:
        print(
            "Bạn có thể xem các chương trình khuyến mãi và mã giảm giá tại trang ưu đãi hoặc bước thanh toán. "
            "Hãy kiểm tra điều kiện áp dụng như giá trị đơn tối thiểu, sản phẩm hợp lệ và thời hạn sử dụng. "
            "Chatbot demo không xác nhận mã nào còn hiệu lực ở thời điểm hiện tại."
        )
    elif normalized_input in [
        "phí vận chuyển",
        "phí ship",
        "ship bao nhiêu",
        "tiền ship",
        "phí giao hàng",
        "giao hàng mất bao nhiêu tiền",
        "giá ship",
        "giá vận chuyển",
        "chi phí vận chuyển",
        "phí giao đến",
        "ship có mất phí",
        "tính phí ship"
    ]:
        print(
            "Phí vận chuyển có thể thay đổi theo địa chỉ nhận hàng, khối lượng sản phẩm, đơn vị giao hàng và ưu đãi đang áp dụng. "
            "Bạn hãy nhập địa chỉ tại bước thanh toán để xem khoản phí dự kiến trước khi xác nhận đơn. "
            "Chatbot demo không tự tính được phí giao hàng thực tế."
        )
    elif normalized_input in [
        "giao hàng bao lâu",
        "bao lâu nhận hàng",
        "bao giờ nhận được",
        "thời gian giao hàng",
        "mấy ngày tới",
        "khi nào giao tới",
        "ship mất bao lâu",
        "mất mấy ngày",
        "giao trong bao lâu",
        "khi nào nhận hàng",
        "bao nhiêu ngày giao",
        "thời gian ship"
    ]:
        print(
            "Thời gian giao hàng dự kiến phụ thuộc vào địa chỉ nhận, kho xuất hàng, đơn vị vận chuyển và thời điểm đặt mua. "
            "Bạn hãy kiểm tra thời gian dự kiến ở bước thanh toán hoặc trong chi tiết đơn hàng sau khi đặt. "
            "Đây chỉ là thời gian ước tính, chatbot demo chưa có dữ liệu vận chuyển trực tiếp."
        )
    elif normalized_input in [
        "nhân viên tư vấn",
        "gặp người thật",
        "liên hệ hỗ trợ",
        "liên hệ shop",
        "hotline",
        "chăm sóc khách hàng",
        "gặp nhân viên",
        "gặp tư vấn viên",
        "số điện thoại shop",
        "liên hệ cửa hàng",
        "tổng đài",
        "hỗ trợ trực tiếp",
        "nói chuyện với nhân viên"
    ]:
        print(
            "Nếu bạn cần nhân viên hỗ trợ trực tiếp, hãy sử dụng mục Liên hệ, Trung tâm trợ giúp hoặc kênh chăm sóc khách hàng chính thức được công bố trên website hoặc ứng dụng của cửa hàng. "
            "Khi trao đổi về đơn hàng, hãy chuẩn bị mã đơn và mô tả vấn đề, không cung cấp mật khẩu hay mã OTP cho người hỗ trợ."
        )
    else:
        print("Xin lỗi, mình chưa nhận diện được câu hỏi này. Bạn có thể hỏi rõ hơn, chẳng hạn: \"Cách đặt hàng?\", \"Phí ship bao nhiêu?\", \"Kiểm tra đơn hàng ở đâu?\" hoặc \"Chính sách đổi trả thế nào?\".")       