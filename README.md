# 🛡️ Compliance-Guard: AI-Powered Financial Transaction Auditor

### 🚀 Overview
**Compliance-Guard** is an automated Python tool designed to streamline the **AML (Anti-Money Laundering)** audit process for Fintech and Banking environments.

As a **Technical Product Owner / Engineering Lead** with a background in Banking (Banco Sabadell) and Data Management, I built this prototype to demonstrate how **Rule-Based Logic** (Pandas) and **Generative AI** can collaborate to reduce false positives in fraud detection.

### 💼 Business Value
In traditional banking, compliance officers manually review thousands of Excel rows. This tool:
1.  **Automates Data Ingestion:** Loads CSV transaction logs instantly.
2.  **Applies Business Logic:** Flags high-risk transactions (Crypto purchases, High-Value transfers) using vectorised operations.
3.  **Generates Narrative Reports:** Simulates an AI Agent creating a human-readable summary for C-Level executives.

### 🛠️ Tech Stack
* **Language:** Python 3.9
* **Data Processing:** Pandas (DataFrames, Vectorisation)
* **Data Generation:** Faker (for synthetic testing scenarios)
* **AI/Reporting:** LangChain Structure (Prepared for LLM integration)

### 📂 Project Structure
* `data_gen.py`: Generates synthetic banking datasets (EUR currency, random anomalies).
* `auditor.py`: Core OOP logic containing the `FinancialAuditor` class and compliance rules.
* `transactions.csv`: Input data (Generated automatically).

### ⚡ How to Run
1. Install requirements:
   ```bash
   pip install pandas faker
   ```

2. Generate mock data:
   ```bash
   python data_gen.py
   ```

3. Run the audit:
   ```bash
   python auditor.py
   ```

### 🔮 Future Roadmap (Product Vision)
* Integrate **OpenAI API** via LangChain to classify transaction types automatically.
* Add a **Streamlit Dashboard** for visual monitoring of "Risk Velocity".
* Connect to live SQL Database (PostgreSQL) instead of CSV.

---
*Created by [Julian Espinosa, PMP](https://www.linkedin.com/in/julianespinosasinisterra) - Open for B2B Contracting in Engineering Leadership & Product.*