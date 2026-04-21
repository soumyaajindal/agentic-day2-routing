# LangGraph Support Workflow (VIP Routing)

This project implements a **minimal, production-minded LangGraph workflow** that:

- Tracks conversation state using a typed `SupportState`
- Routes users based on **user tier** (`vip` vs `standard`)
- Keeps routing logic **explicit, testable, and auditable**

---

## 📁 Project Structure
app.py
requirements.txt

---

## 🧠 Core Concepts

### 1. Typed State (`SupportState`)
- Maintains structured conversation data (messages, user tier, flags)
- Ensures consistency and easier debugging

### 2. Routing Logic
- Explicit branching based on user tier:
  - `vip` → priority handling
  - `standard` → normal flow
- Deterministic and easy to test

### 3. Auditable Flow
- Clear separation of:
  - State
  - Decision (routing)
  - Execution (LLM response)
- Makes behavior predictable in production systems

### 4. Security Principles
- Add .env to your .gitignore file
  - .env must not be committed.

### 5. Install Dependencies
- pip install -r requirements.txt

### 6. How To Run
-python app.py