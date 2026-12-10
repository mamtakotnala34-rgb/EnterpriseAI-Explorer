# EnterpriseAI Explorer – AI Applications Across Business Functions

An interactive Flask web application built for management and MBA students to connect Artificial Intelligence concepts with practical organizational activities across six core business departments.

## Features

1. **Department Explorer (`/departments` & `/departments/<id>`)**: Interactive overview and detailed guides for Marketing, Sales, Finance, Human Resources (HR), Operations, and Supply Chain.
2. **AI Use Case Explorer (`/use-cases`)**: Searchable and filterable library of 24 real-world business AI use cases across departments and technologies.
3. **AI Technology Explainer (`/technologies`)**: Plain-language breakdown of Prediction, Recommendation, Natural Language Processing (NLP), and Computer Vision with step-by-step workflow examples and mapped use cases.
4. **Business Benefits & Impact (`/benefits`)**: Expected organizational value drivers and department-wise qualitative impact profiles (with realistic expectations rather than fabricated metrics).
5. **AI Limitations & Human Responsibilities (`/limitations`)**: Business AI risks, managerial responsibilities, and an interactive oversight scenario checklist reinforcing that *"AI supports human decision-making; it should not completely replace human judgment."*

## Project Structure

```text
EnterpriseAI_Explorer/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   ├── __init__.py
│   └── business_data.py
├── templates/
│   ├── base.html
│   ├── macros.html
│   ├── index.html
│   ├── departments.html
│   ├── department_detail.html
│   ├── use_cases.html
│   ├── technologies.html
│   ├── benefits.html
│   ├── limitations.html
│   └── 404.html
└── static/
    ├── css/
    │   └── style.css
    ├── js/
    │   └── script.js
    └── images/
        └── enterprise_ai_logo.svg
```

## Installation & Running Locally

1. Navigate to the project folder:
   ```powershell
   cd EnterpriseAI_Explorer
   ```
2. (Optional) Create and activate a virtual environment:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
4. Start the Flask application:
   ```powershell
   python app.py
   ```
5. Open your browser and visit `http://127.0.0.1:5000`.

> **Note:** A preconfigured virtual environment (`EnterpriseAI_Explorer\venv`) with `Flask==3.1.0` is already set up in this workspace (with `markupsafe`'s optional C speedup `.pyd` removed for compatibility with Python 3.15.0a1). You can launch the app directly using:
> ```powershell
> cd EnterpriseAI_Explorer
> .\venv\Scripts\python.exe app.py
> ```
