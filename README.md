📊 FinMap AI
Hybrid AI + Rules Financial Data Mapping System

FinMap AI is a hybrid data processing system that transforms messy financial Excel files into a standardized financial schema using a combination of deterministic rules and large language models (Claude).

It is designed to handle real-world financial data inconsistency, where column names vary widely across teams, systems, and reporting formats.

🚀 Key Features
⚙️ Hybrid mapping engine (Rules + AI)
🧠 AI semantic interpretation using Claude
📊 Standardized financial schema output
📁 Batch processing for multiple Excel files
✅ Validation layer ensuring schema completeness
📈 Confidence scoring per mapping
🧾 Structured reporting per file + batch summary
🧠 Problem Statement

Financial datasets are highly inconsistent across organizations.

The same concept may appear as:

Revenue
Gross Top-Line Earnings (FY24)
Operating Performance (Cash Basis)

Traditional rule-based ETL systems fail on this variability, while pure AI systems lack deterministic structure and validation.

💡 Solution

FinMap AI uses a hybrid architecture:

Rule Engine → fast deterministic keyword mapping
AI Engine (Claude) → semantic interpretation of ambiguous financial terms
Validation Layer → ensures output conforms to required schema
Batch Orchestrator → processes multiple Excel files automatically
🏗️ Architecture
Excel Files
     ↓
Ingestion Layer (pandas)
     ↓
Rule Engine ────────┐
                    ├──→ Hybrid Decision Layer → Validation → Output
AI Engine (Claude) ─┘
     ↓
Batch Orchestrator
📊 Standard Schema

The system maps all inputs into the following financial schema:

Revenue
OperatingCost
DSCR
⚙️ How It Works

For each Excel file:

Extract column headers
Run rule-based mapping first
Trigger AI if ambiguity exists
Merge rule + AI outputs
Validate required fields
Generate structured report
📁 Batch Processing

The system automatically processes all .xlsx files in the /data directory.

Example output:

File-level mapping results
Validation status (PASS / FAIL)
Confidence score
Source (rules / AI / hybrid)
Batch summary metrics
🧪 Example Behavior
Structured file (rules-only)
Fast deterministic mapping
No AI required
High confidence
Ambiguous file (AI required)
AI interprets semantic financial language
Example:
“Gross Top-Line Earnings (FY24)” → Revenue
“Debt Service Coverage (Normalized)” → DSCR
📊 Output Example
{
  "file": "example.xlsx",
  "mapping": {
    "Revenue": "Gross Top-Line Earnings",
    "OperatingCost": "Opex - Facilities",
    "DSCR": "Debt Service Coverage"
  },
  "confidence": 0.85,
  "validation": "PASS",
  "source": "ai"
}
💰 Business Value

FinMap AI reduces manual financial data preparation by automating column mapping across inconsistent datasets.

Impact:
⬇ Reduced analyst time spent on spreadsheet normalization
⬆ Faster financial reporting cycles
⬇ Fewer mapping and reconciliation errors
⬆ Scalable processing across large datasets
🔐 Design Principles
Deterministic when possible, AI when necessary
Never trust AI output without validation
Always enforce schema correctness
Fail safely, never silently
Hybrid intelligence > pure rules or pure AI
🧭 Roadmap
Phase 1 (Current)
Hybrid rules + AI mapping system
Batch processing
Validation layer
Phase 2 (Next)
Confidence calibration improvements
Logging + audit trail
Better prompt engineering
Phase 3 (Future)
Agentic self-healing mapping loop
SOX-style audit logging
Human approval workflows
Full enterprise governance layer
⚠️ Known Limitations
AI dependency on external API (Claude)
No persistent audit log yet
No human-in-the-loop approval workflow
Confidence scoring is heuristic, not statistically calibrated
🛠 Tech Stack
Python
Pandas
Anthropic Claude API
Regex-based rule engine
Excel file processing
🧠 Key Insight

“Rules provide structure. AI provides understanding. Validation ensures trust.”

📌 Status

🚧 Active MVP — early-stage system design in progress
🧪 Used for experimentation in hybrid AI + deterministic data pipelines

👤 Author

Built as a technical product + systems design project exploring:

Hybrid AI architectures
Financial data standardization
Agentic system design patterns
