# Chatbot Rule-based chăm sóc khách hàng cửa hàng laptop

Chatbot hỗ trợ chăm sóc khách hàng cho cửa hàng thương mại điện tử kinh doanh laptop. Hệ thống tiếp nhận câu hỏi tiếng Việt, chuẩn hóa nội dung, nhận diện ý định dựa trên bộ từ khóa được khai báo trong các tệp JSON và trả về câu trả lời tương ứng.

Dự án sử dụng mô hình **rule-based**: nội dung phản hồi được xây dựng trước theo từng nhóm nghiệp vụ, không tự sinh câu trả lời bằng mô hình ngôn ngữ.

## 1. Mục tiêu

- Tự động trả lời các câu hỏi thường gặp trong quá trình khách hàng tìm hiểu và mua laptop.
- Tổ chức dữ liệu hỏi đáp theo từng nhóm nghiệp vụ bằng JSON.
- Tách dữ liệu, xử lý câu hỏi và giao diện thành các thành phần riêng biệt để dễ bảo trì.
- Cung cấp API ở backend Python để giao diện web gửi câu hỏi và nhận phản hồi.
- Tạo nền tảng để tiếp tục bổ sung danh mục sản phẩm và các chức năng chăm sóc khách hàng.

## 2. Chức năng chính

| Nhóm nghiệp vụ | Nội dung hỗ trợ |
|---|---|
| Thông tin laptop | Thông tin các thương hiệu laptop |
| Sản phẩm | Tra cứu thông tin sản phẩm laptop |
| Đơn hàng | Hướng dẫn đặt hàng, tra cứu và hủy đơn |
| Thanh toán | Thông tin phương thức thanh toán |
| Giao hàng | Thời gian vận chuyển |
| Chính sách | Đổi trả và bảo hành |

> Phạm vi hiện tại tập trung vào hỏi đáp theo dữ liệu và quy tắc đã khai báo. Chatbot chưa trực tiếp thực hiện giao dịch thanh toán, xác nhận tồn kho, tạo đơn hàng thật hoặc truy vấn trạng thái vận đơn từ hệ thống bán hàng.

## 3. Công nghệ sử dụng

- **Python** – xử lý dữ liệu và logic chatbot ở backend.
- **API backend Python** – tiếp nhận yêu cầu HTTP, gọi các mô-đun xử lý và trả kết quả cho frontend.
- **JSON** – lưu intent, keywords, response và dữ liệu chuẩn hóa.
- **HTML, CSS, JavaScript** – xây dựng giao diện trò chuyện trên trình duyệt.
- **Git/GitHub** – quản lý mã nguồn.

Backend của dự án đã có xử lý API. Tên endpoint, cổng chạy và cách khởi động cần sử dụng đúng theo cấu hình trong mã nguồn hiện tại.

## 4. Kiến trúc và luồng xử lý

```mermaid
flowchart TD
    A[Khách hàng nhập câu hỏi] --> B[Frontend index.html]
    B -->|HTTP Request| C[API Backend Python]
    C --> D[Normalizer]
    D --> E[Matcher]
    F[(Các tệp dữ liệu JSON)] --> E
    E --> G[Response hoặc Fallback]
    G --> C
    C -->|JSON Response| B
    B --> H[Hiển thị câu trả lời]
```

Quy trình hoạt động:

1. Khách hàng nhập câu hỏi trên giao diện web.
2. Frontend gửi nội dung câu hỏi đến API backend.
3. Backend tiếp nhận request và chuyển câu hỏi qua bộ chuẩn hóa.
4. Matcher đối chiếu câu hỏi đã chuẩn hóa với danh sách từ khóa trong các tệp JSON.
5. Nếu tìm thấy luật phù hợp, hệ thống lấy phản hồi tương ứng; nếu không, hệ thống trả về câu trả lời fallback.
6. Backend đóng gói kết quả thành JSON và gửi lại frontend để hiển thị.

## 5. Cấu trúc dữ liệu

Dữ liệu được chia theo nhóm nghiệp vụ để dễ cập nhật. Các tên dưới đây là tên logic của những tệp dữ liệu được sử dụng trong dự án; cần giữ đúng tên và đường dẫn mà `loader.py` và `normalizer.py` đang cấu hình.

| Tệp dữ liệu | Nội dung |
|---|---|
| `laptop_information.json` | Thông tin thương hiệu laptop |
| `products.json` | Tra cứu thông tin sản phẩm laptop |
| `orders.json` | Đặt hàng, tra cứu và hủy đơn |
| `payment.json` | Phương thức thanh toán |
| `shipping.json` | Thời gian giao hàng |
| `policies.json` | Chính sách đổi trả và bảo hành |

### Cấu trúc một luật JSON

```json
{
  "intent": "laptop_brand",
  "keywords": [
    "hãng laptop",
    "thương hiệu laptop"
  ],
  "response": [
    "Cửa hàng cung cấp các thương hiệu laptop."
  ]
}
```

- `intent`: tên định danh của ý định.
- `keywords`: danh sách từ khóa hoặc cụm từ dùng để nhận diện ý định.
- `response`: nội dung phản hồi của chatbot.

## 6. Các thành phần mã nguồn

| Thành phần | Vai trò |
|---|---|
| `main_improve.py` | Chạy thử chatbot ở chế độ bằng frontend |
| `loader.py` | Đọc và tổng hợp các luật từ thư mục dữ liệu JSON |
| `normalizer.py` | Chuẩn hóa câu hỏi trước khi nhận diện |
| `matcher.py` | Đối chiếu câu hỏi với từ khóa và trả phản hồi |
| `index.html` | Giao diện trò chuyện HTML, CSS và JavaScript |

Tên file khởi chạy API và vị trí các thư mục có thể khác nhau tùy cấu trúc repository hiện tại. Khi cập nhật README theo mã nguồn thực tế, hãy giữ nguyên tên file và đường dẫn đang sử dụng trong dự án.

## 7. Cài đặt và chạy dự án

### 7.1. Chuẩn bị môi trường

Cần cài đặt Python và Git. Mở Terminal hoặc PowerShell tại thư mục dự án.

Tạo môi trường ảo trên Windows:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Cài đặt các thư viện từ file yêu cầu của dự án:

```powershell
pip install -r requirements.txt
```

Nếu dự án chưa có `requirements.txt` và backend sử dụng FastAPI, có thể cài bộ thư viện FastAPI tiêu chuẩn:

```powershell
pip install "fastapi[standard]"
```

### 7.2. Khởi động backend API

Khởi động API bằng đúng file backend đang khai báo ứng dụng. Ví dụ, nếu file `main.py` chứa biến `app = FastAPI()`:

```powershell
fastapi dev main_improve.py
```

Hoặc sử dụng Uvicorn với cú pháp:

```powershell
uvicorn main_improve:app --reload
```

Thay `<ten_module>` bằng tên module thực tế chứa đối tượng `app`. Không sử dụng nguyên phần placeholder này làm lệnh chạy.

Nếu backend dùng FastAPI và bật tài liệu API mặc định, có thể mở `/docs` trên địa chỉ backend để xem các route và thử gửi request.

### 7.3. Mở giao diện frontend

Mở `chatbot.html` bằng VS Code Live Server hoặc một web server tĩnh. Sau đó cấu hình biến `API_URL` trong JavaScript của giao diện thành địa chỉ endpoint thực tế của backend.

Ví dụ dạng cấu hình:

```javascript
const API_URL = "http://127.0.0.1:8000/<route-api-thuc-te>";
```

Thay `<route-api-thuc-te>` bằng route đang được khai báo trong backend. Nếu frontend và backend chạy khác origin, backend cần cho phép CORS đối với địa chỉ frontend.

**Lưu ý:** Trong bản giao diện đã được rà soát, `API_URL` đang để trống và JavaScript có nhánh phản hồi minh họa. Muốn giao diện sử dụng backend thật, cần điền đúng URL API; không để `API_URL` rỗng.

## 8. Định dạng trao đổi dữ liệu API

Ví dụ minh họa về request:

```json
{
  "message": "thời gian giao hàng bao lâu?"
}
```

Ví dụ minh họa về response:

```json
{
  "response": "Nội dung trả lời của chatbot."
}
```

Frontend cần đọc được trường `response` dưới dạng chuỗi để hiển thị trong khung hội thoại. Nếu dữ liệu `response` lấy từ JSON nghiệp vụ là danh sách nhiều câu, backend cần ghép danh sách thành chuỗi trước khi trả kết quả.

Đây là ví dụ về cấu trúc dữ liệu trao đổi; hãy đối chiếu với schema và route API thực tế trước khi sử dụng.

## 9. Kiểm thử

Có thể thử chatbot bằng các câu hỏi mẫu:

- `Hãng laptop nào đang được hỗ trợ?`
- `Cách đặt hàng như thế nào?`
- `Có những phương thức thanh toán nào?`
- `Thời gian giao hàng bao lâu?`
- `Chính sách bảo hành thế nào?`
- `Làm sao để hủy đơn hàng?`

Khi kiểm thử tích hợp, cần xác nhận đủ các bước:

1. Frontend gửi request đến đúng endpoint.
2. Backend nhận được nội dung `message`.
3. Backend chuẩn hóa và xử lý câu hỏi.
4. API trả JSON đúng cấu trúc.
5. Frontend nhận và hiển thị nội dung `response`.
6. Trường hợp API lỗi hoặc không nhận diện được câu hỏi được hiển thị phù hợp.

## 10. Hạn chế và hướng phát triển

### Hạn chế cần lưu ý

- Cách so khớp hiện tại dựa trên việc so sánh toàn bộ câu hỏi với từ khóa đã khai báo. Những câu hỏi dài hoặc diễn đạt khác mẫu có thể không được nhận diện.
- Cần bảo đảm các nhóm từ viết tắt, cụm không dấu và từ đồng nghĩa trong `normalization.json` được xử lý đúng theo cấu trúc dữ liệu.
- Chất lượng phản hồi phụ thuộc vào độ bao phủ và tính chính xác của intent, keywords và response.
- Thông tin sản phẩm, tồn kho và chính sách cần được cập nhật từ nguồn có xác thực trước khi sử dụng trong môi trường thực tế.

### Hướng phát triển

- Mở rộng bộ câu hỏi mẫu và đồng bộ chuẩn hóa giữa câu hỏi người dùng với keywords.
- Cải thiện nhận diện câu hỏi dài, lỗi gõ và câu có nhiều ý.
- Bổ sung danh mục laptop để tìm kiếm theo thương hiệu, RAM và nhu cầu sử dụng.
- Kết nối dữ liệu đơn hàng, tồn kho và trạng thái vận chuyển khi có hệ thống nghiệp vụ phù hợp.
- Bổ sung ngữ cảnh hội thoại nhiều lượt và cơ chế chuyển tiếp đến nhân viên hỗ trợ.
- Xây dựng tập kiểm thử độc lập, theo dõi tỷ lệ nhận diện đúng, tỷ lệ fallback và thời gian phản hồi.

## 11. Đóng góp và cập nhật dữ liệu

Khi bổ sung một intent mới:

1. Xác định nghiệp vụ và đặt tên `intent` rõ ràng, duy nhất.
2. Thêm các `keywords` đại diện cho nhiều cách hỏi phổ biến.
3. Viết `response` đúng với nghiệp vụ và dữ liệu đã xác thực.
4. Kiểm tra từ khóa trùng hoặc xung đột với intent khác.
5. Chạy lại kiểm thử để bảo đảm luật mới không làm sai các trường hợp cũ.

---

**Tên dự án:** Chatbot Rule-based chăm sóc khách hàng thương mại điện tử cho cửa hàng bán laptop  
**Phiên bản tài liệu:** README v1.0
