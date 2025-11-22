# 🚀 AI LinkedIn Profile Analyzer

A production-grade AI web application that analyzes LinkedIn profiles from PDF uploads using a multi-agent system powered by **LangChain**, **LangGraph**, and **OpenAI GPT-4**.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-red)
![License](https://img.shields.io/badge/License-MIT-green)

---

## ✨ Features

### 🤖 5 Specialized AI Agents
1. **🕵️ Profile Extractor** - Converts PDF to structured JSON data
2. **⚖️ Recruiter Scorer** - Grades profile (0-100) with ATS compatibility analysis
3. **✍️ Writing Improver** - Rewrites content using STAR method
4. **🔍 Skill Gap Analyzer** - Identifies missing skills and recommends courses
5. **♟️ Strategy Advisor** - Creates personalized 30-60-90 day career roadmap

### 🎨 Professional UI
- Real-time progress tracking with agent-specific updates
- Interactive dashboard with metrics and visualizations
- Copy-to-clipboard functionality for all improved content
- Organized tabs for easy navigation
- Beautiful gradient welcome screen
- Responsive design with smooth animations

### 📄 PDF Report Generation
- Download comprehensive analysis as a professional PDF
- Includes all agent insights and recommendations
- Clean, branded formatting

---

## 📁 Project Structure

```
AI LinkedIn Profile Coach/
├── src/
│   ├── agents/              # 5 AI agents
│   │   ├── extractor.py     # PDF → JSON parser
│   │   ├── recruiter.py     # Profile scorer
│   │   ├── writer.py        # Content improver
│   │   ├── skill_gap.py     # Skill analyzer
│   │   └── strategist.py    # Career advisor
│   ├── pipelines/
│   │   └── main_pipeline.py # LangGraph workflow
│   ├── models/
│   │   └── state.py         # Agent state definitions
│   └── utils/
│       ├── pdf_loader.py    # PDF text extraction
│       └── pdf_generator.py # Report generation
├── app.py                   # Streamlit UI
├── requirements.txt         # Dependencies
├── .env                     # API keys (create this)
├── .gitignore
└── README.md
```

---

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

### Step 1: Clone or Download
```bash
cd "AI LinkedIn Profile Coach"
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Configure API Key
Create a `.env` file in the root directory:
```env
OPENAI_API_KEY=your_openai_api_key_here
```

### Step 4: Run the Application
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

---

## 📖 How to Use

### 1. Get Your LinkedIn PDF
- Go to your LinkedIn profile
- Click **"More"** → **"Save to PDF"**
- Download the PDF file

### 2. Upload & Analyze
- Open the app
- Upload your LinkedIn PDF
- Click **"Run AI Analysis"**
- Wait 30-60 seconds for agents to complete

### 3. Review Results
Navigate through the tabs:
- **📋 Extracted Data** - See parsed profile information
- **⚖️ Recruiter Feedback** - View score, red flags, and green flags
- **✍️ Rewritten Content** - Get improved headlines, about section, and experience
- **🔍 Skill Gaps** - Discover missing skills and learning recommendations
- **🗺️ Strategy** - Follow your personalized 30-60-90 day plan

### 4. Download Report
- Click **"Generate PDF Report"**
- Download your comprehensive analysis

---

## 🔧 Tech Stack

| Component | Technology |
|-----------|-----------|
| **Frontend** | Streamlit |
| **AI Framework** | LangChain + LangGraph |
| **LLM** | OpenAI GPT-4o-mini |
| **PDF Processing** | pypdf |
| **Report Generation** | FPDF |
| **Vector Store** | ChromaDB (optional) |

---

## 🎯 Key Capabilities

### Profile Scoring
- **0-100 Score** based on clarity, completeness, and impact
- **ATS Compatibility** rating (Low/Medium/High)
- **Red Flags** detection (gaps, vague descriptions)
- **Green Flags** identification (metrics, clear progression)

### Content Improvement
- **3 Headline Options** (Professional, Creative, SEO-Optimized)
- **Rewritten About Section** (compelling 1st-person narrative)
- **STAR Method Experience** (Situation, Task, Action, Result)

### Career Guidance
- **Target Role Identification**
- **Missing Skills Analysis** (Hard + Soft)
- **Course Recommendations** (specific certifications)
- **Strategic Roadmap** (30-60-90 day action plan)

---

## 🚀 Future Enhancements

- [ ] Multi-file upload (resume + portfolio)
- [ ] Before/after comparison view
- [ ] Visual analytics dashboard
- [ ] Industry-specific agents
- [ ] User authentication
- [ ] Version history tracking
- [ ] Email report delivery

---

## 🐛 Troubleshooting

### "API Key Error"
- Ensure `.env` file exists in the root directory
- Verify your OpenAI API key is valid
- Check you have API credits available

### "PDF Parsing Failed"
- Ensure PDF is a valid LinkedIn export
- Try re-downloading from LinkedIn
- Check PDF is not password-protected

### "Analysis Timeout"
- Large profiles may take 60-90 seconds
- Check your internet connection
- Verify OpenAI API is not rate-limited

---

## 📝 License

MIT License - feel free to use this project for personal or commercial purposes.

---

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests

---

## 💡 Tips for Best Results

1. **Use Official LinkedIn PDF** - Download directly from LinkedIn for best accuracy
2. **Complete Profile** - More data = better analysis
3. **Review All Tabs** - Each agent provides unique insights
4. **Iterate** - Run analysis after making improvements to track progress

---

## 📧 Support

For issues or questions, please open an issue on GitHub or contact the maintainer.

---

**Built with ❤️ using AI agents**
