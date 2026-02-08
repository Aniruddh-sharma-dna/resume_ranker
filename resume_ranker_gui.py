import tkinter as tk
from tkinter import filedialog, messagebox
import fitz  # PyMuPDF
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ---------------- NLP Functions ----------------
def extract_text_from_pdf(file_path):
    text = ""
    doc = fitz.open(file_path)
    for page in doc:
        text += page.get_text()
    return text


def calculate_similarity(jd_text, resume_text):
    texts = [jd_text, resume_text]
    tfidf = TfidfVectorizer()
    vectors = tfidf.fit_transform(texts)
    similarity = cosine_similarity(vectors[0:1], vectors[1:2])
    return round(float(similarity[0][0]) * 100, 2)


def get_missing_keywords(jd_text, resume_text):
    jd_words = set(jd_text.lower().split())
    resume_words = set(resume_text.lower().split())

    common_words = [
        "python", "java", "sql", "api", "data", "flask", "django",
        "html", "css", "javascript", "machine", "learning",
        "pandas", "numpy"
    ]

    missing = [word for word in common_words if word in jd_words and word not in resume_words]
    return missing


# ---------------- GUI App ----------------
class ResumeRankerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Resume Ranker")
        self.root.geometry("700x550")
        self.root.config(bg="#e8f0fe")

        self.resume_path = ""
        self.jd_path = ""

        # Header
        tk.Label(
            root,
            text="AI Resume Ranker",
            font=("Segoe UI", 22, "bold"),
            bg="#0078D7",
            fg="white",
            height=2
        ).pack(fill="x")

        # Card Frame
        self.card = tk.Frame(root, bg="white", bd=0, relief="ridge")
        self.card.place(relx=0.5, rely=0.55, anchor="center", width=600, height=400)

        # Upload buttons
        tk.Label(
            self.card,
            text="Upload Resume (PDF):",
            font=("Segoe UI", 12),
            bg="white"
        ).pack(pady=(20, 5))

        tk.Button(
            self.card,
            text="Choose Resume",
            command=self.upload_resume,
            width=25,
            font=("Segoe UI", 10)
        ).pack()

        tk.Label(
            self.card,
            text="Upload Job Description (PDF):",
            font=("Segoe UI", 12),
            bg="white"
        ).pack(pady=(25, 5))

        tk.Button(
            self.card,
            text="Choose JD",
            command=self.upload_jd,
            width=25,
            font=("Segoe UI", 10)
        ).pack()

        # Action button
        tk.Button(
            self.card,
            text="Rank Resume",
            command=self.rank_resume,
            bg="#0078D7",
            fg="white",
            font=("Segoe UI", 12, "bold"),
            width=20,
            pady=5
        ).pack(pady=25)

        # Result
        self.result_label = tk.Label(
            self.card,
            text="",
            font=("Segoe UI", 14),
            bg="white",
            fg="green"
        )
        self.result_label.pack()

        # Skills
        self.skills_label = tk.Label(
            self.card,
            text="",
            font=("Segoe UI", 10),
            bg="white",
            justify="left",
            wraplength=500
        )
        self.skills_label.pack(pady=(10, 0))

        # Footer
        tk.Label(
            root,
            text="Made with ❤️ by a Student | AI Project",
            font=("Segoe UI", 10),
            bg="#e8f0fe",
            fg="gray"
        ).pack(side="bottom", pady=10)

    # ------------ Functions ----------------
    def upload_resume(self):
        self.resume_path = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])
        if self.resume_path:
            messagebox.showinfo("Uploaded", "Resume uploaded successfully!")

    def upload_jd(self):
        self.jd_path = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])
        if self.jd_path:
            messagebox.showinfo("Uploaded", "Job Description uploaded successfully!")

    def rank_resume(self):
        if not self.resume_path or not self.jd_path:
            messagebox.showerror("Error", "Please upload both files.")
            return

        resume_text = extract_text_from_pdf(self.resume_path)
        jd_text = extract_text_from_pdf(self.jd_path)

        score = calculate_similarity(jd_text, resume_text)
        missing_skills = get_missing_keywords(jd_text, resume_text)

        # Show score
        self.result_label.config(
            text=f"Match Score: {score}%",
            fg="green" if score >= 70 else "orange" if score >= 40 else "red"
        )

        # Show missing skills
        if missing_skills:
            formatted = "\n• " + "\n• ".join(missing_skills)
            self.skills_label.config(text=f"Missing Skills:{formatted}", fg="#444")
        else:
            self.skills_label.config(text="Great job! No important skills missing.", fg="green")


# ---------------- Run the App ----------------
if __name__ == "__main__":
    root = tk.Tk()
    app = ResumeRankerApp(root)
    root.mainloop()
