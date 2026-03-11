Dưới đây là **README.md hoàn chỉnh bằng tiếng Việt** cho toàn bộ hệ thống **TTS + Pronunciation Scoring API** của Minh Quân. Bạn có thể **copy trực tiếp vào `README.md`** trong project.

---

# English Pronunciation AI API

## 1. Giới thiệu

English Pronunciation AI API là hệ thống backend được xây dựng bằng **FastAPI** nhằm hỗ trợ:

- Chuyển **văn bản thành giọng nói (Text-to-Speech)**
- Chấm điểm **phát âm tiếng Anh của người dùng**

Hệ thống sử dụng mô hình **Wav2Vec2** để phân tích âm thanh và so sánh với câu chuẩn.

API phù hợp cho các ứng dụng:

- Học phát âm tiếng Anh
- Ứng dụng luyện nói
- AI language learning platform
- Chatbot học tiếng Anh

---

# 2. Chức năng chính

Hệ thống gồm 2 module chính:

### 1. Text To Speech (TTS)

Chuyển văn bản thành audio để người dùng nghe cách phát âm chuẩn.

```
text → TTS → audio
```

### 2. Pronunciation Scoring

Người dùng đọc lại câu và hệ thống sẽ chấm điểm phát âm.

```
text chuẩn
      ↓
user speech
      ↓
AI phân tích
      ↓
pronunciation score
```

---

# 3. Kiến trúc hệ thống

Pipeline hoạt động:

```
Text
 ↓
TTS API
 ↓
Audio chuẩn
 ↓
User nghe và đọc lại
 ↓
Upload audio
 ↓
Pronunciation API
 ↓
Wav2Vec2 AI Model
 ↓
Phoneme + Word Analysis
 ↓
Final Pronunciation Score
```

---

# 4. Công nghệ sử dụng

| Công nghệ    | Mô tả                 |
| ------------ | --------------------- |
| Python       | Ngôn ngữ lập trình    |
| FastAPI      | Xây dựng REST API     |
| Uvicorn      | Chạy server           |
| Wav2Vec2     | Phân tích giọng nói   |
| gTTS         | Tạo audio từ text     |
| Transformers | Load mô hình AI       |
| Librosa      | Xử lý audio           |
| g2p-en       | Chuyển text → phoneme |

---

# 5. Cấu trúc project

```
AIphatam
│
├── app
│   │
│   ├── main.py
│   │
│   ├── api
│   │   ├── tts.py
│   │   └── pronunciation.py
│   │
│   ├── services
│   │   ├── tts_service.py
│   │   └── pronunciation_service.py
│   │
│   ├── utils
│   │   └── audio_utils.py
│   │
│   └── models
│
├── audio
│   ├── uploads
│   └── tts
│
└── requirements.txt
```

---

# 6. Cài đặt hệ thống

## 1. Clone project

```
git clone <repository>
cd AIphatam
```

---

## 2. Tạo môi trường ảo

```
python -m venv venv
```

Windows:

```
venv\Scripts\activate
```

Linux/Mac:

```
source venv/bin/activate
```

---

## 3. Cài thư viện

```
pip install -r requirements.txt
```

---

# 7. Chạy server

```
uvicorn app.main:app --reload
```

Server chạy tại:

```
http://127.0.0.1:8000
```

Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

# 8. API Endpoints

## 1. Text To Speech

### GET

```
GET /tts?text=hello
```

Ví dụ:

```
http://127.0.0.1:8000/tts?text=Hello%20everyone
```

API sẽ:

```
text
 ↓
generate audio
 ↓
return mp3
```

Browser có thể **phát audio trực tiếp**.

---

### POST

```
POST /tts
```

Body:

```json
{
  "text": "Hello everyone"
}
```

Response: file audio MP3.

---

# 9. Pronunciation Scoring

Endpoint:

```
POST /pronunciation/score
```

Form data:

| field | type   |
| ----- | ------ |
| audio | file   |
| text  | string |

---

## Ví dụ request

```
audio: speech.wav
text: hello everyone
```

---

## Ví dụ response

```json
{
  "target": "hello everyone",
  "prediction": "hallo every one",
  "audio_score": 98.2,
  "sentence_score": 78.4,
  "word_score": 80.1,
  "phoneme_score": 83.2,
  "final_score": 92.3
}
```

---

# 10. Ý nghĩa điểm

| Điểm   | Đánh giá        |
| ------ | --------------- |
| 90–100 | Phát âm rất tốt |
| 75–90  | Khá tốt         |
| 60–75  | Trung bình      |
| <60    | Cần luyện thêm  |

---

# 11. Lưu model trong project

Tất cả model và dữ liệu được lưu tại:

```
app/models
```

Bao gồm:

```
wav2vec2 model
NLTK data
```

Model chỉ tải **lần đầu khi chạy server**.

---

# 12. Tối ưu hệ thống

Hệ thống đã được tối ưu để:

- Cache model AI
- Cache audio
- Tải model một lần
- Phân tích audio 16kHz

---

# 13. Hướng phát triển trong tương lai

Các cải tiến có thể thực hiện:

- phoneme alignment chính xác hơn
- highlight từ phát âm sai
- highlight phoneme sai
- hiển thị timestamp từng từ
- hỗ trợ nhiều giọng đọc
- hỗ trợ nhiều ngôn ngữ

---

# 14. Ứng dụng

Hệ thống có thể tích hợp vào:

- ứng dụng học tiếng Anh
- chatbot học ngoại ngữ
- nền tảng e-learning
- mobile app luyện phát âm

---

# 15. License

MIT License

---
