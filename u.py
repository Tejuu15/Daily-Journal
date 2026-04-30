from datetime import datetime
from pathlib import Path

from flask import Flask, redirect, render_template_string, request, url_for


app = Flask(__name__)
JOURNAL_FILE = Path("journal.txt")


def add_entry(text: str) -> None:
        date = datetime.now().strftime("%Y-%m-%d %H:%M")
        with JOURNAL_FILE.open("a", encoding="utf-8") as file:
                file.write(f"--- {date} ---\n")
                file.write(text.strip() + "\n\n")


def read_entries() -> str:
        if not JOURNAL_FILE.exists():
                return "No journal entries yet."
        content = JOURNAL_FILE.read_text(encoding="utf-8").strip()
        return content if content else "No journal entries yet."


@app.route("/", methods=["GET", "POST"])
def home():
        if request.method == "POST":
                entry = request.form.get("entry", "").strip()
                if entry:
                        add_entry(entry)
                return redirect(url_for("home"))

        return render_template_string(
                """
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Daily Journal</title>
    <style>
        :root {
            --bg: #f4f2ec;
            --card: #ffffff;
            --text: #1f2937;
            --muted: #6b7280;
            --accent: #1d4ed8;
            --accent-dark: #1e40af;
            --border: #e5e7eb;
        }
        * { box-sizing: border-box; }
        body {
            margin: 0;
            font-family: "Segoe UI", Tahoma, sans-serif;
            background: radial-gradient(circle at top right, #dbeafe, var(--bg));
            color: var(--text);
            min-height: 100vh;
            padding: 24px;
        }
        .wrap {
            max-width: 780px;
            margin: 0 auto;
            display: grid;
            gap: 16px;
        }
        .card {
            background: var(--card);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 18px;
            box-shadow: 0 8px 20px rgba(0, 0, 0, 0.05);
        }
        h1 { margin: 0 0 6px; }
        p { margin: 0; color: var(--muted); }
        textarea {
            width: 100%;
            min-height: 140px;
            margin-top: 12px;
            padding: 12px;
            border-radius: 10px;
            border: 1px solid var(--border);
            resize: vertical;
            font: inherit;
        }
        button {
            margin-top: 10px;
            background: var(--accent);
            color: white;
            border: 0;
            border-radius: 10px;
            padding: 10px 16px;
            cursor: pointer;
            font-weight: 600;
        }
        button:hover { background: var(--accent-dark); }
        pre {
            white-space: pre-wrap;
            word-wrap: break-word;
            margin: 0;
            font-family: Consolas, monospace;
            line-height: 1.45;
        }
    </style>
</head>
<body>
    <main class="wrap">
        <section class="card">
            <h1>Daily Journal</h1>
            <p>Write an entry and it will be saved to journal.txt.</p>
            <form method="post">
                <textarea name="entry" placeholder="Write your thoughts here..." required></textarea>
                <br>
                <button type="submit">Save Entry</button>
            </form>
        </section>

        <section class="card">
            <h2>Saved Entries</h2>
            <pre>{{ entries }}</pre>
        </section>
    </main>
</body>
</html>
                """,
                entries=read_entries(),
        )


if __name__ == "__main__":
        app.run(debug=True)