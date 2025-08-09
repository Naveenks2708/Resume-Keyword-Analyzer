import re
import PyPDF2

# Common stopwords to ignore
STOPWORDS = {"and", "the", "a", "in", "to", "of", "for", "is", "on", "with", "as", "by", "at"}

# List of important skills to track
SKILLS = [
    "python", "java", "c++", "machine learning", "deep learning", "api",
    "data analysis", "sql", "nosql", "aws", "azure", "docker", "kubernetes",
    "linux", "git", "rest", "django", "flask", "html", "css", "javascript"
]

def extract_text_from_pdf(file_path):
    """Extracts all text from a PDF file."""
    with open(file_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
    return text.lower()

def extract_text_from_txt(file_path):
    """Reads plain text from a .txt file."""
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read().lower()

def clean_text(text):
    """Removes punctuation and extra spaces."""
    return re.sub(r'[^a-zA-Z0-9\s]', '', text)

def find_missing_skills(resume_text, job_text):
    missing = []
    for skill in SKILLS:
        if skill not in resume_text and skill in job_text:
            missing.append(skill)
    return missing

if __name__ == "__main__":
    resume_text = clean_text(extract_text_from_pdf("resume.pdf"))
    job_text = clean_text(extract_text_from_txt("sample_job_description.txt"))

    missing_skills = find_missing_skills(resume_text, job_text)

    print("\n🔍 Missing Skills in Your Resume:")
    print("-----------------------------------")
    if missing_skills:
        for skill in missing_skills:
            print(skill)
    else:
        print("✅ Your resume already contains the key skills from the job description!")
