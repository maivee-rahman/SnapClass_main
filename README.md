# 🎓 SnapClass
### Making Attendance Faster Using AI

SnapClass is an AI-powered attendance management system designed to simplify classroom attendance using **Face Recognition and Voice Recognition**.

Built with Python and Streamlit, the project explores how AI/ML technologies can solve everyday problems in education by making attendance tracking faster, smarter, and more convenient.

## ✨ Key Features

- **Face Recognition:** Identify registered students using facial embeddings.
- **Voice Recognition:** Support voice-based attendance using voice embeddings.
- **Teacher Portal:** Register teachers, create subjects, and manage classroom attendance.
- **Student Portal:** Register using name, face, and optional voice enrollment.
- **Subject Management:** Create, share, and enroll in subjects using subject codes.
- **Attendance Analytics:** Track attendance records and visualize student participation.

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Language | Python |
| UI | Streamlit |
| Database | Supabase (PostgreSQL) |
| Face Recognition | dlib, scikit-learn |
| Voice Processing | Librosa, Resemblyzer |
| Machine Learning | PyTorch |
| Data Processing | NumPy, Pandas |
| Security | bcrypt |

## 🚀 Getting Started

**1. Clone the repository**
```bash
git clone <your-repository-url>
cd SnapClass_main
```

**2. Install dependencies**
```bash
py -3.12 -m venv venv
pip install -r requirements.txt
```

**3. Configure Supabase**

Add your Supabase credentials to `.streamlit/secrets.toml`.

**4. Run SnapClass**
```bash
streamlit run app.py
```

## 📁 Project Structure

```text
SnapClass_main/
│
├── src/
│   ├── components/    # Reusable UI components
│   ├── database/      # Supabase integration
│   ├── pipelines/     # Face and voice processing
│   ├── screens/       # Teacher and student screens
│   └── ui/            # Layout and styling
│
├── .streamlit/        # Local configuration and secrets
├── app.py             # Application entry point
├── requirements.txt
└── .gitignore
```

## 🎯 Project Motivation

As an aspiring AI/ML engineer, I believe artificial intelligence becomes truly valuable when applied to practical problems.

SnapClass is part of my journey of exploring machine learning, computer vision, and audio processing while building something that can make everyday educational activities more efficient.

This project is a continuous learning experience, and I am actively improving its functionality, performance, and user experience.

## 🔮 Future Improvements

- Smarter attendance analytics and reporting.
- Improved face and voice recognition accuracy.
- Enhanced authentication and data protection.
- Cloud deployment and improved scalability.

## 👨‍💻 Developer

**Maivee Rahman**

- [GitHub](https://github.com/maivee-rahman)
- [LinkedIn](https://www.linkedin.com/in/md-maivee-rahman-58b6a4358/)

---

*Built with curiosity, code, and a passion for AI. ❤️*

**Note:** SnapClass is an ongoing development project. Face and voice embeddings are sensitive biometric data; use appropriate consent, access controls, and secure backend configuration before deploying with real student data.