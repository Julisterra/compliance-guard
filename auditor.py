import pandas as pd
# from langchain.llms import OpenAI (Descomentar si tienes API Key)

class FinancialAuditor:
    def __init__(self, file_path):
        self.file_path = file_path
        self.df = None
        self.suspicious_tx = None

    def load_data(self):
        """Loads transaction data into a Pandas DataFrame."""
        try:
            self.df = pd.read_csv(self.file_path)
            print(f"📂 Data loaded: {len(self.df)} records.")
        except FileNotFoundError:
            print("❌ Error: File not found. Run data_gen.py first.")

    def run_compliance_check(self, threshold=10000):
        """
        Rule-Based Logic: Flags transactions over a certain threshold 
        or involving high-risk crypto assets.
        """
        print(f"🔍 Running compliance check (Threshold: €{threshold})...")
        
        # Lógica de Negocio (Business Logic)
        self.suspicious_tx = self.df[
            (self.df['amount'] > threshold) | 
            (self.df['type'] == 'CRYPTO_BUY')
        ].copy()
        
        count = len(self.suspicious_tx)
        print(f"⚠️  Alert: {count} suspicious transactions detected.")
        return self.suspicious_tx

    def generate_ai_report(self):
        """
        Simulates an AI Agent summarizing the risk.
        In production, this would connect to GPT-4 via LangChain.
        """
        if self.suspicious_tx is None or self.suspicious_tx.empty:
            return "No risks detected."

        total_risk_vol = self.suspicious_tx['amount'].sum()
        
        # Prompt Engineering simulado
        report = f"""
        *** AI AUDIT SUMMARY ***
        DATE: {pd.to_datetime('today').date()}
        --------------------------------
        ANALYSIS:
        The system has flagged high-volume movements totaling €{total_risk_vol:,.2f}.
        Primary risk vectors identified:
        1. Large Transfers (>10k EUR) indicating potential AML risks.
        2. Crypto-asset interactions requiring KYC verification.
        
        RECOMMENDED ACTION:
        - Freeze flagged accounts pending Manual Review.
        - Generate SAR (Suspicious Activity Report) for ID {self.suspicious_tx.iloc[0]['transaction_id']}...
        """
        return report

if __name__ == "__main__":
    auditor = FinancialAuditor('transactions.csv')
    auditor.load_data()
    auditor.run_compliance_check(threshold=15000)
    print(auditor.generate_ai_report())