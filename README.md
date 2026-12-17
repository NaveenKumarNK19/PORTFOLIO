# PORTFOLIO — Naveen Kumar R

AI/ML Research & Systems Engineer Portfolio showcasing 5 flagship systems (including 2 patent-pending and 2 journal-submitted works), interactive collision-free architecture diagrams, live low-token Gemini demos, pure-Python BM25 RAG Q&A, and Streamlit Community Cloud deployment.

## Highlights
- **Flagship Systems**: Reliability-Aware Multimodal CNC Fault Diagnosis (`v5.0`), Adaptive Learning Platform (*Patent Pending & Journal Under Review*), GenMLAgent Multi-Agent AutoML (*Patent Pending*), 3D Brain Cancer Segmentation & Classification (`0.1078` Dice Loss, `96.52%` Acc), and MorphoQNet Quantum-Classical Histopathology (*Journal Under Review*).
- **Applied Projects**: Industrial Defect Detection & Localization (`DINOv2` + `MobileNetV3`), AI Doctor's Assistant for Rural Clinic (`DocBot RAG`), and Soil Moisture RL Controller (`DQN`).
- **Zero-Cost Cloud Ready**: Built for Streamlit Community Cloud (`1.3 MB` repo, `<1 GB` RAM, `$0` Gemini Free Tier + Gmail SMTP).

## Deploy on Streamlit Community Cloud
1. Push this repository to GitHub (`NaveenKumarNK19/PORTFOLIO`).
2. Connect it at [share.streamlit.io](https://share.streamlit.io) with main file `app.py`.
3. Add secrets in **App Settings → Secrets**:
   ```toml
   GEMINI_API_KEY = "your-free-google-ai-studio-key"
   GMAIL_USER = "naveenkumargr70@gmail.com"
   GMAIL_APP_PASSWORD = "your-16-char-google-app-password"
   ```

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```
