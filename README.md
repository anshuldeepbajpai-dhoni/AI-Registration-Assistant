# 🎓 AI Registration Assistant

An AI-powered web application that helps students with course registration, eligibility checking, registration guidance, and AI-based query support using Google's Gemini API.

---

## 📌 Project Overview

The AI Registration Assistant simplifies the student course registration process by providing:

- Student registration form
- Course eligibility checking
- Course recommendations
- Registration guidance
- AI-powered chatbot using Gemini
- SQLite database for storing student information

---

## 🚀 Features

### 👤 Student Registration
- Full Name
- Roll Number
- Branch
- Semester
- CGPA

### 📚 Course Selection
Students can choose from available university courses stored in the database.

### ✅ Eligibility Checker
Checks student eligibility based on:
- Minimum CGPA
- Required Semester

### 💡 Course Recommendation
Suggests suitable courses based on:
- Branch
- Semester
- CGPA

### 🤖 AI Registration Assistant
Powered by Google Gemini API.

Students can ask questions like:
- Can I register for Machine Learning?
- What is the registration process?
- Suggest courses for Semester 6.
- What is the minimum CGPA for Deep Learning?

### ❓ FAQ Section
Provides answers to common registration questions.

---

# 🛠️ Technology Stack

| Category | Technology |
|----------|------------|
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Flask (Python) |
| Database | SQLite |
| AI | Google Gemini API |
| Environment | Python Dotenv |

---

# 📂 Project Structure

```text
registration-assistant/
│
├── app.py
├── chatbot.py
├── recommendation.py
├── database.py
├── registration.db
├── requirements.txt
├── .env
│
├── templates/
│   ├── index.html
│   ├── dashboard.html
│   ├── chat.html
│
├── static/
│   ├── style.css
│   ├── script.js
│
└── README.md
```

---

# ⚙️ Installation

## 1. Clone Repository

```bash
git clone https://github.com/yourusername/registration-assistant.git
```

---

## 2. Navigate to Project

```bash
cd registration-assistant
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Create Environment File

Create a `.env` file.

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

---

## 5. Initialize Database

```bash
python database.py
```

---

## 6. Run Application

```bash
python app.py
```

Open your browser:

```
http://127.0.0.1:5000
```

---

# 💬 AI Chat Assistant

Open:

```
http://127.0.0.1:5000/chat
```

Example Questions:

- Hello
- Can I register for Machine Learning?
- Suggest courses for Semester 6.
- What documents are required for registration?
- Explain the registration process.

---

# 📊 Eligibility Rules

The system checks eligibility using:

- Student Semester
- Student CGPA
- Course Requirements

Example:

| Course | Minimum CGPA | Semester |
|---------|--------------|-----------|
| Data Mining | 7.0 | 5 |
| Machine Learning | 7.5 | 6 |
| Artificial Intelligence | 7.0 | 5 |
| Cloud Computing | 6.5 | 5 |
| Deep Learning | 8.0 | 7 |

---

# 📸 Screenshots

- Home Page
- Eligibility Dashboard
- AI Chat Assistant

(Add screenshots here if available.)

---

# 🔮 Future Improvements

- Student Login System
- Admin Dashboard
- Email Notifications
- PDF Registration Receipt
- OCR-based Document Verification
- Multi-language Support
- Voice-based AI Assistant

---

# 👨‍💻 Author

**Anshul Deep Bajpai**

B.Tech CSE (AI & ML)

MG Institute of Management & Technology

Lucknow, India

---

# 📄 License

This project is developed for educational and internship purposes.