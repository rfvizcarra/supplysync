# 📦 SupplySync: Community Supply Board

**SupplySync** is a real-time coordination platform designed for local organizations in New Brunswick to communicate their exact supply needs (Food, Clothing, Hygiene, etc.) both to the public and—crucially—among themselves.

## 🧐 The Challenge

Community organizations are often overwhelmed by the sheer physical volume of generous donations. As seen in local distribution centers, mountains of unsorted clothing and mixed goods create logistical bottlenecks, requiring countless hours of staff time to process.

The problem isn't a lack of generosity; it's a lack of **coordination**.

**SupplySync** turns the "donation mountain" into an organized, manageable stream. By showing donors exactly what is needed (and what is overstocked), we ensure every donation is useful, timely, and goes straight to helping a neighbor rather than adding to a pile.

---

## ✨ Features

* **Organization Dashboards:** Private login for NGOs to update status levels.  
* **Live Supply Board:** Public-facing grid using intuitive color indicators:  
  * 🔴 **Urgent Need** (Red)  
  * 🟡 **Running Low** (Yellow)  
  * 🟢 **Overstocked** (Green)  
* **Automated Timestamps:** Every update is logged with a local timezone adjustment (UTC-3).  
* **Detailed Profiles:** Dedicated pages for each organization pulling from a central JSON database.  
* **Mobile-First Design:** A clean, dark-themed UI built for accessibility.

## 🛠️ Tech Stack

* **Backend:** FastAPI (Python)  
* **Database:** SQLite with SQLAlchemy ORM  
* **Templating:** Jinja2  
* **Styling:** Modern CSS3 Custom Properties  
* **Data Handling:** JSON for organization metadata

## 🚀 Getting Started

### Prerequisites

* Python 3.10+  
* A virtual environment (`.venv`)

### Installation

1. **Clone the repository:**  
     
   git clone \[https://github.com/yourusername/supplysync.git\](https://github.com/yourusername/supplysync.git)  
     
   cd supplysync  
     
2. **Set up and activate your virtual environment:**  
     
   * **Windows:**  
       
     python \-m venv .venv  
       
     .venv\\Scripts\\activate  
       
   * **Mac/Linux:**  
       
     python3 \-m venv .venv  
       
     source .venv/bin/activate

     
3. **Install dependencies:**  
     
   pip install fastapi uvicorn sqlalchemy jinja2 python-multipart  
     
4. **Run the server:**  
     
   uvicorn main:app \--reload

---

## 📂 Project Structure

supplysync/

├── main.py              \# Core application logic and routing.

├── models.py            \# Database schema definitions.

├── database.py          \# Database connection configuration.

├── organizations.json   \# Static metadata for NGOs.

├── requirements.txt     \# List of required Python packages.

├── .gitignore          \# Files to exclude from Git (test.db, .venv).

└── pages/               \# Frontend assets.

    ├── static/          \# CSS and project images.

    └── templates/       \# HTML templates (Jinja2).

## 🤖 AI Disclosure

This project was developed in collaboration with **Gemini (Google AI)**.

### Why AI was used:

The AI served as a pair-programmer to accelerate the transition from a conceptual idea to a functional Full-Stack application. It was utilized to ensure "bulletproof" routing, clean database architecture, and rapid UI prototyping.

### To what extent:

* **Architecture:** Designed the SQLite schema and cookie-based authentication flow.  
* **Code Generation:** Assisted in writing FastAPI routes, SQLAlchemy models, and Jinja2 logic.  
* **Refactoring:** Audited code to remove redundancies, optimize CSS, and fix timezone logic.  
* **Debugging:** Troubleshooting routing and rendering issues.

*Final logic, organization metadata, and project requirements were directed and verified by the human developer.*

### **🤖 Responsible AI & Technical Design**

This project was developed using a **"Human-in-the-Loop" AI-assisted workflow** with Google Gemini.

* **Transparency:** AI was used to accelerate the development of the CRUD operations (Create, Read, Update, Delete) and to ensure the SQLAlchemy models adhered to database best practices.  
* **Security & Logic:** While AI assisted with boilerplate code, all core logic—specifically the **Cookie-based session authentication** and the **New Brunswick timezone adjustment (-3h UTC)**—was human-directed and manually verified to ensure data integrity.  
* **Architectural Soundness:** AI was used as a code reviewer to refactor the initial prototype, moving from hard-coded variables to a centralized `organizations.json` architecture. This ensures the system is "Monday-Ready"—it can be scaled to include new shelters without changing a single line of Python code.

---

## 📄 License

This project is open-source and available under the MIT License.

