# 🚀 AI Interview Stress Testing System

An AI-powered testing framework designed to evaluate the robustness, reliability, and performance of an AI Interview & Assessment System through stress testing, failure injection, and adversarial scenarios.

This project focuses on identifying system weaknesses, testing API behavior under load, and validating session handling and scoring mechanisms.

---

## 📌 Features

✅ Functional Testing of scoring system

✅ Stress Testing (API timeout & crash simulation)

✅ Failure Injection for robustness validation

✅ Session Handling & Interruption Testing

✅ Modular Test Suite for multiple system components

✅ Report Generation (Final Report + Weakness Report)

---

## 🏗️ Project Structure

AI_INTERVIEW_ASS_STRESS_TESTING
│
├── app
│   ├── config.py              # Configuration settings
│   ├── evaluator.py           # Scoring logic
│   ├── main.py                # Main application entry point
│   └── utils.py               # Helper functions
│
├── reports
│   ├── final_report.pdf       # Final testing report
│   └── weakness_report.md     # Identified weaknesses
│
├── Tests
│   ├── test_ai_system.py
│   ├── test_analytics.py
│   ├── test_fairness.py
│   ├── test_flow_controller.py
│   ├── test_llm.py
│   ├── test_proctoring.py
│   ├── test_research.py
│   ├── test_scoring.py
│   └── test_session.py
│
├── .env                       # Environment variables (API keys)
├── .gitignore                 # Ignore sensitive files
├── requirements.txt           # Dependencies
└── README.md

---

## ⚙️ Tech Stack

**Language:** Python

**Libraries & Tools:**

* Requests
* python-dotenv
* Gemini API (LLM evaluation)
* PyTest (for testing modules)

---

## 🚀 How It Works

📥 User provides input via main application

🧠 System evaluates input using scoring logic

⚡ Test scripts simulate:

* API failures
* Stress conditions
* Session interruptions

📊 Outputs are analyzed for system behavior

📤 Results are documented in reports

---

## 🧠 Core Modules

### 🔹 Main App (`app/main.py`)

Handles user input and generates AI-based score.

### 🔹 Evaluator (`app/evaluator.py`)

Implements scoring logic for responses.

### 🔹 Flow Controller Tests

Simulates API timeout and crash scenarios.

### 🔹 Session Module Tests

Tests session interruption and data persistence.

---

## 📦 Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/AleezaMajid/AI_Interview_Ass_Stress_Testing.git
cd AI_Interview_Ass_Stress_Testing
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Setup Environment Variables

Create a `.env` file:

```
GEMINI_API_KEY=your_api_key_here
```

---

## ▶️ Run the Project

### Run Main Application

```bash
python app/main.py
```

### Run Test Cases

```bash
python Tests/test_flow_controller.py
python Tests/test_session.py
```

---

## 📥 Sample Input

```
I know Python
```

## 📤 Sample Output

```
Enter answer: I know Python  
Score: 8
```

---

## 📊 Testing Highlights

| Test Type         | Scenario             | Result          |
| ----------------- | -------------------- | --------------- |
| Functional        | Random input scoring | Score generated |
| Functional        | Meaningful input     | Higher score    |
| Stress            | API timeout          | Handled         |
| Failure Injection | API crash            | Simulated       |
| Negative          | Session interruption | Data lost       |

---

## ⚠️ Identified Weaknesses

* Session data loss on interruption
* API instability under load
* Lack of input validation
* Limited error handling

👉 Detailed report available in:
`reports/weakness_report.md`

---

## 🔐 Security

* `.env` is ignored to protect API keys
* Sensitive files excluded via `.gitignore`

---

## 🎯 Use Cases

* AI system stress testing
* Backend reliability testing
* Interview system validation
* QA & testing practice projects

---

## 🚀 Future Enhancements

📊 Improved scoring accuracy

🔄 Session recovery system

⚡ Async API handling

📈 Advanced monitoring & logging

---

## 👨‍💻 Author

Developed by **Aleeza Majid**
As part of AI Interview & Assessment System testing project.
