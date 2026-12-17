"""Structured portfolio content, verified project metrics, and RAG knowledge chunks."""

PROFILE = {
    "name": "Naveen Kumar R",
    "headline": "AI/ML Research & Systems Engineer",
    "subheadline": (
        "M.Tech CSE (AI & ML) @ VIT Vellore • Building trustworthy, explainable, "
        "and reliability-aware AI systems across Multimodal Industrial AI, "
        "Medical Imaging, Quantum Deep Learning, and Multi-Agent LLMs."
    ),
    "location": "Walajapet / Vellore, India",
    "phone": "+91 80720 58115",
    "email": "naveenkumargr70@gmail.com",
    "github": "https://github.com/NaveenKumarNK19",
    "linkedin": "https://www.linkedin.com/in/naveen-kumar-r",  # Update with exact profile slug if needed
    "education": [
        {
            "institution": "Vellore Institute of Technology (VIT), Vellore",
            "degree": "M.Tech – Computer Science and Engineering (Artificial Intelligence & Machine Learning)",
            "period": "2025 – Present",
            "focus": "Multimodal Fault Diagnosis, Adaptive Cognitive Systems, Multi-Agent AutoML, 3D Medical Imaging, Quantum Deep Learning",
        },
        {
            "institution": "Panimalar Engineering College",
            "degree": "B.E. – Electrical and Electronics Engineering",
            "period": "2020 – 2024",
            "focus": "Signal Processing, Embedded Systems, Control & Applied Machine Learning",
        },
    ],
    "certifications": [
        {
            "title": "Machine Learning Course with IITM Pravartak",
            "issuer": "GUVI / IITM Pravartak",
            "period": "Dec 2023 – May 2024",
        },
        {
            "title": "Advanced Diploma in Python Programming (ADPP)",
            "issuer": "Certification Program",
            "period": "Jul 2022 – Nov 2022",
        },
    ],
    "skills": {
        "Languages": ["Python", "C", "C++", "Java", "SQL"],
        "AI / ML & Deep Learning": [
            "PyTorch", "TensorFlow", "scikit-learn", "U-Net / 3D CNNs",
            "ConvNeXt", "Vision Transformers", "Multimodal Fusion", "Evidential Deep Learning (DST)",
        ],
        "GenAI, Agents & RAG": [
            "LangGraph", "Multi-Agent Systems", "RAG (Chroma / BM25)",
            "OpenRouter / Gemini / Local LLMs", "Prompt Engineering", "Chain-of-Thought XAI",
        ],
        "Specialized & Explainable AI": [
            "Explainable AI (Grad-CAM, XAI)", "Quantum Deep Learning (PennyLane VQC)",
            "Bayesian Knowledge Tracing (BKT)", "Open-Set OOD Detection", "AST Static Analysis",
        ],
        "Backend & Deployment": [
            "FastAPI", "PostgreSQL", "Streamlit", "Plotly", "Docker / Git",
        ],
    },
    "research_interests": [
        "Reliability-Aware & Trustworthy AI",
        "Medical Image Analysis & 3D Segmentation",
        "Explainable AI (XAI)",
        "Multi-Agent LLM Systems",
        "Quantum Machine Learning (QML)",
    ],
}

FLAGSHIP_PROJECTS = [
    {
        "id": "sem4_cnc",
        "title": "Reliability-Aware Multimodal Industrial Fault Diagnosis",
        "subtitle": "CNC Metal-Milling Condition Monitoring under Sensor Uncertainty (v5.0)",
        "semester": "SEM 4 • Capstone Research",
        "status_badge": "Research & Engineering System",
        "status_color": "cyan",
        "metrics": [
            {"label": "Closed-Set Acc (M7 DST)", "value": "92.34%"},
            {"label": "Open-Set OOD F1 (M8)", "value": "96.69%"},
            {"label": "M8 OOD Accuracy", "value": "97.36%"},
            {"label": "Safety Policy", "value": "3-Way Gate"},
        ],
        "problem": (
            "Industrial CNC milling relies on heterogeneous sensors (48 kHz acoustic microphones, "
            "51.2 kHz vibration accelerometers, and MTConnect controller logs). Standard classifiers "
            "fail silently when a sensor drops out, degrades with noise, or encounters an unseen fault."
        ),
        "architecture": [
            "Dual-Path Physics-Aligned Preprocessing: 128-bin Log-Mel + 6-D loudness for audio; STFT + 12-D physics stats (RMS, Kurtosis, Crest, Skew) for vibration; 55-D shortcut-free MTConnect telemetry.",
            "Modality Encoders + Bidirectional Cross-Attention: AudioEncoderV5, HybridVibrationEncoderV5, and TabularEncoderV5 (128-D each) fused via cross-attention.",
            "Model 7 (Calibrated Evidential DST v5): Presence-aware reliability gate + Bounded Evidential Heads + Conflict-Discounted Dempster-Shafer Theory + Temperature Calibration.",
            "Model 8 (Open-Set Variant): 2-Class Evidential DST + CosineMixup to flag unfamiliar out-of-distribution (OOD) defects.",
            "Unified Dual-Trigger Policy & Phase 2 Local LLM Reporter: Deterministic policy selects DIAGNOSE, REOBSERVE, or ESCALATE; structured JSON feeds a Local LLM Shift-In-Charge Reporter.",
        ],
        "why_it_stands_out": (
            "Strict run-level splitting prevents temporal autocorrelation leakage, and the deterministic "
            "decision policy—not the LLM—owns all safety-critical diagnostic decisions."
        ),
        "tech": ["PyTorch", "Evidential DST", "Cross-Attention", "Open-Set OOD", "Signal Processing", "Local LLM"],
    },
    {
        "id": "sem3_adaptive",
        "title": "Adaptive Learning Platform",
        "subtitle": "Knowledge-Graph-Driven Cognitive Tutoring & Multi-Language Coding Lab",
        "semester": "SEM 3 • Full-Stack AI System",
        "status_badge": "Patent Filed / Pending • Journal Under Review",
        "badges": [
            {"text": "Patent Filed / Pending", "color": "amber"},
            {"text": "Journal Under Review", "color": "purple"},
        ],
        "status_color": "amber",
        "metrics": [
            {"label": "Courses", "value": "14 Tracks"},
            {"label": "Scoring Engines", "value": "Linear + BKT"},
            {"label": "Cohort Benchmark", "value": "50 Archetypes"},
            {"label": "Py / C / C++ / Java", "value": "4 Languages"},
        ],
        "problem": (
            "Generic LLM tutors hallucinate grades, skip prerequisites, and lack persistent cognitive "
            "models of what a student actually remembers over time."
        ),
        "architecture": [
            "Deterministic Governance: FastAPI + PostgreSQL + Chroma RAG (`BAAI/bge-small-en-v1.5`). Python—not the LLM—owns prerequisite gates, answer-key grading, mastery updates, and course completion.",
            "Dual Scoring Engines: Locked linear mastery update alongside Bayesian Knowledge Tracing (BKT) with latency penalties, 3-tier hint discounting, and slip/guess modulation.",
            "Ebbinghaus Spaced Repetition: Memory retention modeling R(t) = exp(-t / S) where stability S scales with verified mastery; flags concepts below 75% retention or >14 days elapsed.",
            "AST Static Analysis & Execution Visualizer: Step-by-step Python frame/heap tracer, cyclomatic complexity, and code-smell detection (shadowed built-ins, bare excepts, mutating during iteration).",
            "LeetCode-Style Coding Lab & Dynamic Course Builder: Subprocess runners for Python, C, C++, and Java with hidden test cases, plus syllabus PDF-to-DAG course generation.",
        ],
        "why_it_stands_out": (
            "Separates LLM explanation from deterministic mastery math (`Learn -> Practice -> Verify -> Recommend -> Confirm -> Update`), "
            "validated across a 50-student synthetic cohort of 12 learner archetypes."
        ),
        "tech": ["FastAPI", "PostgreSQL", "Chroma RAG", "BKT", "Ebbinghaus Model", "Python AST", "Jinja2"],
    },
    {
        "id": "sem2_genmlagent",
        "title": "GenMLAgent: Autonomous Multi-Agent AutoML",
        "subtitle": "Self-Healing End-to-End CSV-to-Deployable ML Pipeline",
        "semester": "SEM 2 • Generative AI",
        "status_badge": "Patent Filed / Pending",
        "status_color": "amber",
        "metrics": [
            {"label": "Orchestration", "value": "LangGraph"},
            {"label": "Preprocessing", "value": "Multi-Agent Debate"},
            {"label": "Recovery", "value": "Self-Healing"},
            {"label": "Output", "value": "Model + App"},
        ],
        "problem": (
            "Traditional AutoML tools act as black boxes and crash on messy real-world CSVs with "
            "schema anomalies, missingness patterns, or runtime code errors."
        ),
        "architecture": [
            "LangGraph StateGraph SOP: Connects Ingestion, Kaggle Search, Preprocessing, Feature Engineering, AutoML, CodeGen, Visualization, Frontend, and Packaging agents.",
            "Multi-Agent Debate System: Multiple agents debate preprocessing strategies to reach consensus before mutating data.",
            "Meta-Learning Engine: Uses dataset fingerprinting (rows, columns, types, distributions) to optimize model family selection.",
            "Self-Healing Pipeline & XAI Reasoning Logger: Automated error recovery on execution failures paired with chain-of-thought decision logging for full transparency.",
        ],
        "why_it_stands_out": (
            "Converts raw CSVs or Kaggle queries into trained models, visualizations, and deployable "
            "applications with auditable reasoning logs."
        ),
        "tech": ["LangGraph", "Multi-Agent Debate", "Meta-Learning", "Self-Healing Code", "Chain-of-Thought XAI", "Python"],
    },
    {
        "id": "sem2_dl_brain",
        "title": "3D Brain Cancer Segmentation & Classification",
        "subtitle": "Volumetric MRI Tumor Localization & Explainable Diagnosis",
        "semester": "SEM 2 • Deep Learning",
        "status_badge": "Completed Research Pipeline",
        "status_color": "emerald",
        "metrics": [
            {"label": "Classification Acc", "value": "96.52%"},
            {"label": "Validation Dice Loss", "value": "0.1078"},
            {"label": "Architecture", "value": "3D U-Net + CNN"},
            {"label": "Modality", "value": "Volumetric MRI"},
        ],
        "problem": (
            "2D slice-by-slice MRI analysis loses critical 3D spatial context across tumor boundaries, "
            "hurting both volumetric estimation and clinical interpretability."
        ),
        "architecture": [
            "Volumetric Preprocessing: Intensity normalization, noise reduction, and 3D patch-based training for memory-efficient robustness.",
            "3D U-Net Segmentation: Accurately localizes tumor sub-regions in volumetric MRI scans, achieving a 0.1078 Dice Loss on validation data.",
            "Tumor Classification Module: Achieves 96.52% accuracy for tumor type prediction.",
            "Explainable Volumetric Visualization: Backend + Frontend pipeline for inspecting segmented 3D tumor regions and volume metrics.",
        ],
        "why_it_stands_out": (
            "Combines high-precision 3D volumetric segmentation (0.1078 Dice Loss) with 96.52% "
            "classification accuracy in a full backend/frontend clinical workflow."
        ),
        "tech": ["3D U-Net", "3D CNNs", "Medical Imaging", "Volumetric MRI", "Patch Training", "XAI"],
    },
    {
        "id": "set_morphoqnet",
        "title": "MorphoQNet: Multi-Cancer XAI & Quantum Deep Learning",
        "subtitle": "Hybrid Quantum-Classical CNNs with Adaptive Gating on Patient-Disjoint BreaKHis",
        "semester": "SET Project • Research Manuscript",
        "status_badge": "Journal Submitted / Under Review",
        "status_color": "purple",
        "metrics": [
            {"label": "ROC-AUC (5-Seed)", "value": "0.841 ± 0.016"},
            {"label": "Accuracy", "value": "77.7% ± 4.1%"},
            {"label": "Macro-F1", "value": "0.730 ± 0.069"},
            {"label": "Quantum Circuit", "value": "8-Qubit VQC"},
        ],
        "problem": (
            "Many quantum-classical pathology papers evaluate on synthetic data or image-level splits "
            "that leak patient identity, inflating accuracy."
        ),
        "architecture": [
            "Strict Patient-Disjoint Benchmark: 1,820 frames from BreaKHis 400x split strictly by patient (57 train, 8 val, 16 test) across 5 random seeds.",
            "CIELAB Reinhard Stain Normalization + Dual-Pathway Morphological Stem: Couples ImageNet-pretrained ConvNeXt-Tiny with Sobel, LoG, and morphological gradient filters.",
            "8-Qubit Parameterized Variational Quantum Circuit (VQC): Simulated via PennyLane (`lightning.qubit` float64 adjoint differentiation) with shallow depth (L=3) to avoid barren plateaus.",
            "Adaptive Per-Feature Gating + Grad-CAM: Arbitrates between classical and quantum embeddings and generates clinical Grad-CAM heatmaps.",
        ],
        "why_it_stands_out": (
            "Demonstrates honest empirical rigor: outperforms morphological baselines (+0.097 Macro-F1, p=0.043) "
            "and VGG16 (+0.091, p=0.047) while transparently reporting empirical parity with ConvNeXt-Tiny."
        ),
        "tech": ["PennyLane (VQC)", "PyTorch", "ConvNeXt-Tiny", "Grad-CAM XAI", "CIELAB Stain Norm", "Statistical Testing"],
    },
]

MINOR_PROJECTS = [
    {
        "id": "minor_aoi",
        "title": "Industrial Defect Detection & Localization",
        "tagline": "Dual-Engine AOI SCADA Workstation (DINOv2 + MobileNetV3)",
        "description": (
            "Mixed-line Automated Optical Inspection (AOI) suite pairing DINOv2 with a coreset memory bank "
            "for spatial defect localization and MobileNetV3 for multi-class classification behind a role-authenticated SCADA UI."
        ),
        "metrics": [
            {"label": "Localizer", "value": "DINOv2"},
            {"label": "Classifier", "value": "MobileNetV3"},
            {"label": "Memory", "value": "Coreset Bank"},
        ],
        "tech": ["PyTorch", "DINOv2", "MobileNetV3", "Coreset Memory Bank", "OpenCV", "Streamlit"],
    },
    {
        "id": "minor_rural_doc",
        "title": "AI Doctor's Assistant for Rural Clinic",
        "tagline": "DocBot RAG Clinical Triage & Protocol QA",
        "description": (
            "Multi-format clinical RAG assistant (PDF/DOCX/PNG/TXT via unstructured) using BGE embeddings, "
            "persistent ChromaDB, LangChain ConversationalRetrievalChain with BufferMemory, and local/cloud LLM triage."
        ),
        "metrics": [
            {"label": "Embeddings", "value": "BGE"},
            {"label": "Vector DB", "value": "ChromaDB"},
            {"label": "Memory", "value": "Conversational"},
        ],
        "tech": ["LangChain", "ChromaDB", "BGE Embeddings", "Unstructured", "Ollama / Gemini", "Streamlit"],
    },
    {
        "id": "minor_soil_rl",
        "title": "Soil Moisture RL Controller",
        "tagline": "Deep Q-Network (DQN) Smart Irrigation",
        "description": (
            "Closed-loop DQN irrigation controller trained across Rice, Wheat, and Cotton under 5 randomized "
            "temperature/humidity evaporation scenarios (500-episode evaluation: 127.40 avg return, 343/500 full survival)."
        ),
        "metrics": [
            {"label": "Avg Return (500 Ep)", "value": "127.40"},
            {"label": "Normal Weather", "value": "180.48"},
            {"label": "Full Survival", "value": "343 / 500"},
        ],
        "tech": ["PyTorch DQN", "Custom Crop-Soil Env", "Evaporation Physics", "Python"],
    },
]

SOIL_RL_PER_CROP = [
    {"Crop": "Rice", "Episodes": 161, "Avg_Return": 139.07, "Survival_Rate": 72.0},
    {"Crop": "Cotton", "Episodes": 167, "Avg_Return": 125.24, "Survival_Rate": 68.9},
    {"Crop": "Wheat", "Episodes": 172, "Avg_Return": 118.58, "Survival_Rate": 65.1},
]

SOIL_RL_PER_SCENARIO = [
    {"Scenario": "Normal", "Avg_Return": 180.48, "Survival_Rate": 90.8},
    {"Scenario": "Mixed", "Avg_Return": 138.05, "Survival_Rate": 74.8},
    {"Scenario": "Low All", "Avg_Return": 130.77, "Survival_Rate": 68.5},
    {"Scenario": "Extreme", "Avg_Return": 107.84, "Survival_Rate": 60.0},
    {"Scenario": "High All", "Avg_Return": 58.99, "Survival_Rate": 39.2},
]

MORPHOQNET_BENCHMARK = [
    {"Architecture": "MorphoQNet (Gate)", "Macro_F1": 0.730, "Accuracy": 0.777, "ROC_AUC": 0.841, "Balanced_Acc": 0.721},
    {"Architecture": "Fixed Weight Fusion", "Macro_F1": 0.725, "Accuracy": 0.775, "ROC_AUC": 0.840, "Balanced_Acc": 0.715},
    {"Architecture": "Concatenation Fusion", "Macro_F1": 0.717, "Accuracy": 0.764, "ROC_AUC": 0.832, "Balanced_Acc": 0.708},
    {"Architecture": "ConvNeXt-Tiny (Fine-tune)", "Macro_F1": 0.709, "Accuracy": 0.766, "ROC_AUC": 0.825, "Balanced_Acc": 0.697},
    {"Architecture": "Swin-T", "Macro_F1": 0.686, "Accuracy": 0.757, "ROC_AUC": 0.827, "Balanced_Acc": 0.672},
    {"Architecture": "ResNet-18", "Macro_F1": 0.675, "Accuracy": 0.749, "ROC_AUC": 0.823, "Balanced_Acc": 0.662},
    {"Architecture": "VGG16", "Macro_F1": 0.639, "Accuracy": 0.718, "ROC_AUC": 0.781, "Balanced_Acc": 0.643},
    {"Architecture": "MorphoCNN", "Macro_F1": 0.633, "Accuracy": 0.714, "ROC_AUC": 0.778, "Balanced_Acc": 0.627},
    {"Architecture": "Quantum-Only Head (Ablated)", "Macro_F1": 0.463, "Accuracy": 0.526, "ROC_AUC": 0.548, "Balanced_Acc": 0.499},
]


def build_rag_corpus() -> list[dict]:
    """Build compact, high-signal chunks for pure-Python BM25 retrieval."""
    chunks = [
        {
            "id": "profile_overview",
            "title": "Naveen Kumar R — Profile, Contact & Education",
            "text": (
                f"{PROFILE['name']} is an {PROFILE['headline']} pursuing M.Tech CSE (AI & ML) at "
                "Vellore Institute of Technology (VIT), Vellore (2025–Present), after a B.E. in EEE "
                "from Panimalar Engineering College (2020–2024). Location: Walajapet / Vellore, India. "
                f"Email: {PROFILE['email']}. Phone: {PROFILE['phone']}. GitHub: {PROFILE['github']}. "
                "Certifications: Machine Learning Course with IITM Pravartak (GUVI, Dec 2023–May 2024) "
                "and Advanced Diploma in Python Programming (ADPP, Jul–Nov 2022)."
            ),
        },
        {
            "id": "skills_summary",
            "title": "Technical Skills & Research Interests",
            "text": (
                "Languages: Python, C, C++, Java, SQL. "
                "AI/ML & Deep Learning: PyTorch, TensorFlow, scikit-learn, 3D U-Net, 3D CNNs, ConvNeXt, "
                "Vision Transformers, Multimodal Cross-Attention, Evidential Deep Learning (DST). "
                "GenAI & Agents: LangGraph, Multi-Agent Systems, RAG (Chroma, BM25), Gemini, OpenRouter, Local LLMs. "
                "Specialized: Explainable AI (Grad-CAM, Chain-of-Thought), Quantum Deep Learning (PennyLane VQC), "
                "Bayesian Knowledge Tracing (BKT), Open-Set OOD Detection, Python AST Static Analysis. "
                "Backend: FastAPI, PostgreSQL, Streamlit, Plotly."
            ),
        },
    ]
    for proj in FLAGSHIP_PROJECTS:
        metrics_str = ", ".join(f"{m['label']}: {m['value']}" for m in proj["metrics"])
        arch_str = " ".join(proj["architecture"])
        chunks.append({
            "id": proj["id"],
            "title": f"{proj['title']} ({proj['status_badge']})",
            "text": (
                f"Project: {proj['title']} — {proj['subtitle']}. Semester: {proj['semester']}. "
                f"IP/Publication Status: {proj['status_badge']}. Key Metrics: {metrics_str}. "
                f"Problem: {proj['problem']} Architecture: {arch_str} "
                f"Standout: {proj['why_it_stands_out']} Tech: {', '.join(proj['tech'])}."
            ),
        })
    for minor in MINOR_PROJECTS:
        chunks.append({
            "id": minor["id"],
            "title": minor["title"],
            "text": (
                f"Additional Project: {minor['title']} ({minor['tagline']}). "
                f"{minor['description']} Tech: {', '.join(minor['tech'])}."
            ),
        })
    return chunks
