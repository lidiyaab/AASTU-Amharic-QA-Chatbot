# An Amharic Question-Answering Bot for AASTU Student Services

Academic NLP prototype (ARIN6012), not an official university service. No GPU or external LLM is needed.

## Quick start
- **Offline demo:** double-click `index.html` in Chrome/Edge. The browser uses embedded JavaScript TF-IDF vectors and bilingual answers; source links require internet. The supplied HTML matched the saved Python intent predictions for all 30 test cases (ambiguous counted as unknown). Run `node scripts/check_browser.js` to repeat this parity check.
- **Python:** create a virtual environment, `pip install -r requirements.txt`, then `python app.py`. The Gradio app runs locally, without a public share link.
- **Reproduce experiments:** launch `jupyter notebook` from the repository root and open `AASTU_Student_Services_Chatbot.ipynb`. Run cells in order. In Colab, unzip this package and change directory to the extracted folder before running; install dependencies first. The notebook starts from the 92-row annotated question bank, not the private raw survey export.
- The archived `models/chatbot_model.joblib` is the student's original saved artifact. Only load trusted joblib files; the application rebuilds vectors from CSV instead. Exact original package versions other than amseg 2.3 were not recorded.

## Method
Baseline: basic Unicode/text cleaning, character TF-IDF (2–5 grams), cosine similarity. Improved: amseg + context-gated Romanized spelling dictionary. Hybrid: 70% normalized similarity + 30% consonant skeleton similarity for detected Romanized queries. All use the same expanded corpus. Selected model: improved, threshold 0.40 and distinct-intent margin 0.05. Similarity is not factual confidence.

## Data source and provenance
- A Google Forms export contained 24 submissions and 93 nonempty question fields. Initial deduplication retained 92. The final corpus retained 91 survey-export questions (authorship not independently verified) and 26 AI-assisted multilingual variants after further deduplication, totaling 117 entries / 76 intents. Do not equate 91 with independently collected human questions. Student reported permission for anonymized sharing; consent documentation and exact collection dates were not independently verified. The original raw survey is intentionally excluded. `scripts/extract_questions.py` documents initial extraction. `data/annotated_questions.csv` contains the original 92 annotated entries; `data/knowledge_base.csv` contains the expanded bank. The annotation used manually/AI-assisted assigned intents and bilingual responses, with row-specific source URL, answer origin and verification status. Review date recorded in the data: 2026-12-16.
- University webpages and public Telegram notices were used as source leads for answers, with secondary Temari notices. Historical dates are not current policy. Private group conversations were not verified. Exact source URLs are recorded per row (below). No redistribution licenses were established; the corpus includes authored summaries rather than full copied notices. Confirm source terms and permission before public publication.
- Validation (16) and test (30) questions are AI-assisted, labeled pilot examples, not additional respondents. The test covers eight in-domain intents (8 Amharic, 8 Romanized, 8 English) and six out-of-domain examples. No exact normalized test overlap with bank or validation was found. Near-duplicate/semantic leakage is not ruled out.

### Recorded answer sources
- https://helpdesk.aastu.edu.et
- https://t.me/AASTU_Registrar
- https://t.me/cep_aastu
- https://t.me/s/aastusu2012?before=8159
- https://t.me/s/pir2011
- https://t.me/s/pir2011?before=6424
- https://temari.et/news/aastu-continuing-education-entrance-exam-2019-ec
- https://temari.et/news/astu-aastu-entrance-results-2019-ec
- https://temari.et/news/astu-aastu-reporting-days-2019-ec
- https://www.aastu.edu.et/Application/Application/user_signup
- https://www.aastu.edu.et/admission/
- https://www.aastu.edu.et/freshmaninfo/
- https://www.aastu.edu.et/freshmaninfo/ ; https://t.me/s/aastusu2012?before=431
- https://www.aastu.edu.et/registrar/
- https://www.aastu.edu.et/student-service/
- https://www.aastu.edu.et/student/

## Results
| Model | Accuracy | Macro precision | Macro recall | Macro F1 |
|---|---:|---:|---:|---:|
| Baseline | 63.33% | 78.01% | 55.00% | 59.50% |
| Improved | 73.33% | 82.05% | 65.00% | 68.45% |
| Hybrid | 73.33% | 82.05% | 65.00% | 68.45% |

All selected thresholds 0.40. Validation accuracy: baseline 62.50%, improved/hybrid 68.75%. Improved Romanized accuracy 87.5% (baseline 50%), Fidel 75%, English 50%, OOD rejection 83.33%. Linguistic gap increased from 25 to 37.5 percentage points. The hybrid yielded no additional aggregate gain. These metrics measure intent retrieval on a small pilot, not factual accuracy. Original run results and plots are preserved in `results/` and `figures/`.

## Ethics and limitations
117 records scanned with zero matches to the implemented phone, student ID, and non-institutional email patterns. Regex does not cover all names/IDs/addresses. Manual review is required. The expanded bank has 11 source-supported, 27 historical, 11 partial, 26 clarification, and 42 unverified-referral entries. Responses include warnings and sources. One unrelated cooking query was falsely accepted. The system is single-turn retrieval, not generative or a live university database. More genuine questions, verified answers, balanced paraphrases and a larger independent evaluation are needed.

## Publishing / presentation
After confirming privacy, consent, and source permissions, upload the repository contents (not the private raw survey or original notebook outputs) to GitHub. For GitHub Pages choose Settings > Pages > Deploy from a branch > main / (root). `index.html` is the entry point. Update the report cover with the actual repository URL before submission. The website is fully offline except source links; keep a local copy as presentation backup.

## Reproducibility note
The package was reorganized from the uploaded notebook and backup. Saved prediction metrics were recomputed and the JavaScript retrieval parity was checked. A fresh execution of the Python notebook/app in this packaging environment was not possible without amseg; install the dependencies and run once before submission.
