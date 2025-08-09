# Resume Keyword Analyzer

A Python tool that compares your resume with a job description and highlights missing skills.  
Perfect for improving your resume to match Applicant Tracking Systems (ATS) and increasing your interview chances.

---

## 🚀 Features
- Extracts text from PDF resumes.
- Compares against a plain-text job description.
- Detects missing skills (e.g., Python, AWS, SQL, Docker).
- Works with multi-word skills like "machine learning".
- Fully customizable skill list.

---

## 📂 Project Structure
```
resume-keyword-analyzer/
│── resume_analyzer.py           # Main script
│── requirements.txt             # Dependencies
│── resume.pdf                    # Your resume file
│── sample_job_description.txt    # Example job description
│── README.md                     # Project documentation
```

---

## 🛠 Installation

1. **Clone the repository**  
```bash
git clone https://github.com/yourusername/resume-keyword-analyzer.git
cd resume-keyword-analyzer
```

2. **Install dependencies**  
```bash
pip install -r requirements.txt
```

---

## 📄 Usage

1. Place your resume as `resume.pdf` in the project folder.  
2. Create a `sample_job_description.txt` file using the sample below.  
3. Run the script:  
```bash
python resume_analyzer.py
```

---

## 🧾 Sample Job Description
Copy this into `sample_job_description.txt`:
```
We are seeking a Python developer with experience in machine learning, data analysis, AWS, and Docker.
Candidates should be familiar with REST APIs, SQL databases, and Git for version control.
Experience with Flask or Django frameworks is a plus.
```

---

## 💡 Example Output
```
🔍 Missing Skills in Your Resume:
-----------------------------------
aws
data analysis
docker
git
machine learning
python
rest
sql
```

---

## 📜 License
MIT License — feel free to use and modify this project.
