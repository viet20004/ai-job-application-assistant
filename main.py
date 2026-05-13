from groq import Groq

import os
from dotenv import load_dotenv
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def phan_tich_jd(noi_dung_jd: str, kinh_nghiem_ban: str) -> str:
    prompt = f"""
Bạn là chuyên gia tuyển dụng. Hãy phân tích JD sau và giúp ứng viên:

=== JD ===
{noi_dung_jd}

=== KINH NGHIỆM ỨNG VIÊN ===
{kinh_nghiem_ban}

Hãy trả về:
1. TOP 5 yêu cầu quan trọng nhất của JD
2. Điểm mạnh của ứng viên phù hợp với JD
3. 3 bullet points CV nên viết (theo chuẩn STAR)
4. Đoạn email xin việc ngắn (~100 từ), tự nhiên, không sáo rỗng
"""
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

# ---- CHẠY THỬ ----
jd = """
Tìm kiếm AI Builder biết dùng Claude Code, AG để build mini-tools,
script tự động hoá, prototype nhanh từ business ideas của Founder.
Yêu cầu: có kinh nghiệm thực chiến, biết prompt AI sinh code.
"""

kinh_nghiem = """
- Biết Python cơ bản
- Đang tự build project đầu tiên dùng AI API
- Có tư duy logic, thích tự động hoá
- Đang học Agentic Coding
"""

ket_qua = phan_tich_jd(jd, kinh_nghiem)
print(ket_qua)