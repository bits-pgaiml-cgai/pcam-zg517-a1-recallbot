from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    out = root / "README.docx"

    doc = Document()
    for section in doc.sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.9)
        section.right_margin = Inches(0.9)

    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)

    def h(text: str, level: int = 1) -> None:
        doc.add_heading(text, level=level)

    def p(text: str) -> None:
        doc.add_paragraph(text)

    def bullets(items: list[str]) -> None:
        for item in items:
            doc.add_paragraph(item, style="List Bullet")

    def numbered(items: list[str]) -> None:
        for item in items:
            doc.add_paragraph(item, style="List Number")

    def add_table(headers: list[str], rows: list[list[str]]) -> None:
        table = doc.add_table(rows=1 + len(rows), cols=len(headers))
        table.style = "Table Grid"
        for i, header in enumerate(headers):
            cell = table.rows[0].cells[i]
            cell.text = header
            for run in cell.paragraphs[0].runs:
                run.bold = True
        for r_i, row in enumerate(rows):
            for c_i, val in enumerate(row):
                table.rows[r_i + 1].cells[c_i].text = val
        doc.add_paragraph()

    title = doc.add_heading("RecallBot V31 — LMS Submission Guide", 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    sub = doc.add_paragraph()
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = sub.add_run(
        "BITS Pilani WILP · PGAIML · PCA MZG517 Conversational Generative AI\n"
        "Mini Project 1 · Variant V31 · Individual"
    )
    run.bold = True

    h("1. Project identity")
    add_table(
        ["Field", "Value"],
        [
            ["Author", "Venkata Srinivasa Rao Tunuguntla"],
            ["BITS ID", "2025paml586"],
            ["Email", "2025paml586@wilp.bits-pilani.ac.in"],
            ["GitHub user", "venkat-tunuguntla"],
            ["Organization", "bits-pgaiml-cgai"],
            ["Repository", "https://github.com/bits-pgaiml-cgai/pcam-zg517-a1-recallbot"],
            ["LMS zip name", "2025paml586_V31_MP1.zip"],
            ["Domain", "Clinic appointment desk"],
            ["Twist", "B. Time-bound facts (valid_from / valid_to)"],
            ["STM window k", "5 turns"],
            ["Context window", "4,096 tokens"],
            ["Scale (Task 5)", "5,000 daily users"],
        ],
    )
    p("Clone or browse the full source and history here:")
    bullets(["https://github.com/bits-pgaiml-cgai/pcam-zg517-a1-recallbot"])

    h("2. What this zip contains")
    p(
        "This LMS package is a self-contained copy of the project folder "
        "(without .git / .venv). Key submission artifacts at the package root:"
    )
    bullets(
        [
            "README.docx — this guide (structure + where to find everything)",
            "README.md — short technical overview also shown on GitHub",
            "report.pdf — graded project report",
            "video_link.txt — Google Drive link to the demo video",
            "TEAM.md — authorship / variant metadata",
            "requirements.txt — Python dependencies",
        ]
    )

    h("3. Repository / folder structure")
    add_table(
        ["Path", "Purpose"],
        [
            ["src/", "Application code: NLU, dialogue, retrieval (BM25/dense/RRF), memory, NLG, evals, sessions"],
            ["src/memory/", "Semantic + episodic memory modules"],
            ["data/", "KB markdown, probes, surprise probes, conversation fixtures"],
            ["data/kb/", "Clinic policy/FAQ documents (time-bound policies included)"],
            ["index/", "Built BM25 + dense vector indexes"],
            ["memory/", "Persisted user memory across Session A → B (JSON / JSONL / NPY)"],
            ["logs/", "Append-only tool/LLM call log (calls.jsonl)"],
            ["results/", "All evaluation outputs (NLU, retrieval, probes, ablation, surprise, plots)"],
            ["db/", "SQLite clinic DB used by booking tools"],
            ["skills/", "Procedural memory prompts (system + booking steps)"],
            ["docs/", "Architecture + Prayogshala setup guides"],
            ["notebooks/", "Walkthrough notebook RecallBot_V31_Clinic_Desk.ipynb"],
            ["scripts/", "Bootstrap, data generation, report PDF, run_all"],
            ["tests/", "Unit tests (BM25 / RRF and related)"],
        ],
    )

    h("4. Architecture — where to look")
    p("Primary architecture write-up:")
    bullets(
        [
            "docs/ARCHITECTURE.md — pipeline diagram, memory homes (STM / semantic / episodic / procedural), Twist B filtering",
            "README.md — short function map",
            "report.pdf — design narrative, diagrams, and evaluation discussion",
        ]
    )
    p("Runtime pipeline (code entry points):")
    bullets(
        [
            "NLU: src/nlu.py → parse_utterance / intent + entities",
            "State: src/state.py → DialogueState",
            "Dialogue manager: src/dialogue.py → DialogueManager.handle_turn",
            "Tools: src/tools.py → search_kb / get_appointment / book_slot",
            "Retrieval: src/bm25.py, src/embeddings.py, src/rrf.py, src/retrieval.py",
            "Memory: src/memory/ + skills/*.md",
            "NLG: src/nlg.py (Ollama if available, else template)",
            "Sessions: src/run_session.py (A then B as separate processes)",
            "Surprise Session C: src/run_surprise.py",
        ]
    )

    h("5. Report, video, and authorship")
    add_table(
        ["Artifact", "Location"],
        [
            ["Project report (PDF)", "report.pdf (package root)"],
            ["Demo video link", "video_link.txt → Google Drive sharing URL"],
            ["Author / BITS ID / email", "TEAM.md"],
            ["Markdown overview", "README.md"],
        ],
    )

    h("6. Test results and evaluation evidence — where to look")
    p("All graded run outputs live under results/. Open these first:")
    add_table(
        ["Evidence", "File(s)"],
        [
            ["NLU accuracy", "results/nlu_accuracy.json"],
            ["Retrieval hit-rate", "results/hit_rate.csv"],
            ["Probe results (main)", "results/probe_results.csv and results/probe_results_*.csv"],
            ["Ablation summary", "results/ablation_summary.json"],
            ["Semantic memory P/R", "results/semantic_precision_recall.json"],
            ["Episodic weights", "results/episodic_weights.json"],
            ["STM token plot", "results/plots/stm_tokens.png"],
            ["Cost / scale (Task 5)", "results/cost_scale.json"],
            ["Surprise probes (before)", "results/surprise_probe_results_before.csv, surprise_summary_before.json"],
            [
                "Surprise probes (after)",
                "results/surprise_probe_results.csv, surprise_summary_after.json, surprise_before_after.json",
            ],
            ["Tool / LLM call audit log", "logs/calls.jsonl"],
            ["Persisted cross-session memory", "memory/state_U1.json, semantic_U1.*, episodic_U1.jsonl"],
        ],
    )
    p("Automated unit tests:")
    bullets(["tests/ — run with: python -m pytest tests/ -q"])

    h("7. How to reproduce (quick pointers)")
    p("Full commands are in README.md. Bootstrap scripts:")
    bullets(
        [
            "Prayogshala (Ubuntu, graded MiniLM): scripts/prayogshala_bootstrap.sh — see docs/PRAYOGSHALA_SETUP.md",
            "Local Windows (dev): scripts/local_windows_bootstrap.ps1",
            "End-to-end runner: python scripts/run_all.py",
            "Notebook walkthrough: notebooks/RecallBot_V31_Clinic_Desk.ipynb",
        ]
    )
    p("Integrity notes:")
    bullets(
        [
            "Session B is a separate process; memory is loaded from memory/ (not in-process state).",
            "logs/calls.jsonl is append-only from application code.",
            "BM25, RRF, episodic scoring, chunker, state tracker, DM, and memory CRUD are custom (no LangChain / LlamaIndex for those).",
        ]
    )

    h("8. Decoding settings")
    add_table(
        ["Turn type", "Temperature"],
        [
            ["Task / booking / KB", "0 (greedy)"],
            ["Open chitchat", "0.3"],
        ],
    )

    h("9. Recommended reading order for evaluators")
    numbered(
        [
            "Open this README.docx and TEAM.md for identity + GitHub URL.",
            "Open report.pdf for the full write-up.",
            "Open video_link.txt and play the demo.",
            "Skim docs/ARCHITECTURE.md and src/ for implementation.",
            "Inspect results/ (especially ablation_summary.json, probe_results*.csv, surprise_before_after.json) and logs/calls.jsonl.",
            "Optionally clone the live GitHub repo for history and to re-run scripts.",
        ]
    )

    footer = doc.add_paragraph()
    footer_run = footer.add_run(
        "\nPackage: 2025paml586_V31_MP1.zip  ·  "
        "Repo: https://github.com/bits-pgaiml-cgai/pcam-zg517-a1-recallbot"
    )
    footer_run.italic = True

    doc.save(out)
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
