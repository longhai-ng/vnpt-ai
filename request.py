import requests
from config import config
headers = {
    'Authorization': config.AUTHORIZATION,
    'Token-id': config.TOKEN_ID_SMALL,
    'Token-key': config.TOKEN_KEY,
    'Content-Type': 'application/json',
}


question =  "Một nhà nghiên cứu đang kiểm định giả thuyết không $ H_0: \\mu = 50 $ đối với giả thuyết thay thế $ H_1: \\mu > 50 $ bằng cách sử dụng một mẫu có kích thước $ n = 36 $ từ một quần thể có phân phối chuẩn với phương sai chưa biết. Giá trị trung bình mẫu là $ \\bar{x} = 53 $ và độ lệch chuẩn mẫu là $ s = 6 $. Trong số các phát biểu sau, phát biểu nào là đúng về giá trị thống kê t?",
choices = [
      "Giá trị thống kê t nhỏ hơn 1,0",
      "Giá trị thống kê t nằm trong khoảng từ 1,0 đến 1,5",
      "Giá trị thống kê t nằm trong khoảng từ 1,5 đến 2,0",
      "Giá trị thống kê t nằm trong khoảng từ 2,0 đến 2,5",
      "Giá trị thống kê t lớn hơn 2,5",
      "Giá trị thống kê t chính xác bằng 1,0",
      "Giá trị thống kê t chính xác bằng 1,5",
      "Giá trị thống kê t chính xác bằng 2,0",
      "Giá trị thống kê t chính xác bằng 2,5",
      "Giá trị thống kê t không thể xác định được mà không có mức ý nghĩa"
    ]
# Tạo string lựa chọn
choices_str = ""
for i, choice in enumerate(choices):
    choices_str += f"{chr(65+i)}. {choice}\n"

content = f"""
Câu hỏi: {question}

Lựa chọn:
{choices_str}

Câu trả lời trả về hãy là đáp án đúng duy nhất một chữ cái đại diện cho đáp án đó
"""

json_data = {
    'model': 'vnptai_hackathon_small',
    'messages': [
    {
        'role': 'user',
        'content': content,
    },
    ],
    'temperature': 0.3,
    'top_p': 1.0,
    'top_k': 20,
    'n': 1,
    'max_completion_tokens': 200,
}

response = requests.post(
    
    'https://api.idg.vnpt.vn/data-service/v1/chat/completions/vnptai-hackathon-small', 
    headers=headers,
    json = json_data)

print(response.json())
print(f"Đây là câu trả lời của LLM: \n{response.text}")