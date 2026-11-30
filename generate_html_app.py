import json

with open('questions_data.json', 'r') as f:
    questions = json.load(f)

json_data_str = json.dumps(questions)

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>SQL Clues &amp; Interview Prep Deck · Snowflake Interview Lab</title>
  
  <!-- Matching Course Design System Fonts -->
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/space-grotesk@5/300.css">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/space-grotesk@5/700.css">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/ibm-plex-sans@5/300.css">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/ibm-plex-sans@5/400.css">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/ibm-plex-sans@5/600.css">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/jetbrains-mono@5/400.css">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/jetbrains-mono@5/700.css">

  <style>
    :root {{
      --bg: #F2F6FA;
      --card: rgba(255, 255, 255, 0.92);
      --card-solid: #FFFFFF;
      --card2: #E9EFF5;
      --ink: #0B1B2B;
      --ink2: #46596B;
      --ink3: #7F90A2;
      --line: rgba(11, 27, 43, 0.11);
      --line2: rgba(11, 27, 43, 0.22);
      --ice: #0A86C2;
      --ice-s: #DCEFF9;
      --teal: #0B8A6A;
      --teal-s: #DAF3EB;
      --amber: #B86F00;
      --amber-s: #FFF0D4;
      --violet: #6D28D9;
      --violet-s: rgba(109, 40, 217, 0.10);
      --red: #C93C3C;
      --red-s: #FCE4E4;
      --grid: rgba(10, 134, 194, 0.055);
      --f-head: "Space Grotesk", sans-serif;
      --f-body: "IBM Plex Sans", sans-serif;
      --f-mono: "JetBrains Mono", monospace;
    }}

    [data-theme="dark"] {{
      --bg: #07111C;
      --card: rgba(15, 29, 44, 0.86);
      --card-solid: #0F1D2C;
      --card2: #16293B;
      --ink: #E5EDF5;
      --ink2: #9DB0C3;
      --ink3: #687D91;
      --line: rgba(229, 237, 245, 0.10);
      --line2: rgba(229, 237, 245, 0.22);
      --ice: #4CC3F0;
      --ice-s: rgba(76, 195, 240, 0.13);
      --teal: #3FD3A8;
      --teal-s: rgba(63, 211, 168, 0.13);
      --amber: #FFB938;
      --amber-s: rgba(255, 185, 56, 0.13);
      --violet: #A78BFA;
      --violet-s: rgba(167, 139, 250, 0.13);
      --red: #FF7070;
      --red-s: rgba(255, 112, 112, 0.14);
      --grid: rgba(76, 195, 240, 0.045);
    }}

    * {{ box-sizing: border-box; margin: 0; padding: 0; }}

    body {{
      font-family: var(--f-body);
      color: var(--ink);
      line-height: 1.6;
      font-size: 15px;
      background:
        radial-gradient(1100px 600px at 88% 4%, var(--ice-s), transparent 62%),
        radial-gradient(950px 550px at 8% 35%, var(--teal-s), transparent 60%),
        radial-gradient(1000px 600px at 80% 72%, var(--violet-s), transparent 60%),
        linear-gradient(var(--grid) 1px, transparent 1px) 0 0 / 34px 34px,
        linear-gradient(90deg, var(--grid) 1px, transparent 1px) 0 0 / 34px 34px,
        var(--bg);
      background-attachment: fixed;
      min-height: 100vh;
      padding-bottom: 80px;
    }}

    .container {{
      max-width: 1200px;
      margin: 0 auto;
      padding: 0 28px;
    }}

    /* Top Sticky Navigation */
    .topbar {{
      position: sticky;
      top: 0;
      z-index: 100;
      background: var(--card);
      backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--line);
      padding: 12px 28px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 32px;
    }}

    .topbar-left {{
      display: flex;
      align-items: center;
      gap: 12px;
    }}

    .back-btn {{
      font-family: var(--f-mono);
      font-size: 12px;
      font-weight: 600;
      color: var(--ice);
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 5px 12px;
      border-radius: 8px;
      background: var(--ice-s);
      border: 1px solid rgba(10, 134, 194, 0.25);
      transition: all 0.15s;
    }}

    .back-btn:hover {{
      background: var(--ice);
      color: #fff;
    }}

    .brand-title {{
      font-family: var(--f-head);
      font-size: 15px;
      font-weight: 700;
      letter-spacing: -0.01em;
      color: var(--ink);
    }}

    .topbar-right {{
      display: flex;
      align-items: center;
      gap: 10px;
    }}

    .btn {{
      font-family: var(--f-mono);
      font-size: 12px;
      font-weight: 600;
      padding: 7px 14px;
      border-radius: 99px;
      border: 1px solid var(--line2);
      background: var(--card2);
      color: var(--ink);
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: all 0.15s;
      user-select: none;
    }}

    .btn:hover {{
      border-color: var(--ice);
      color: var(--ice);
      background: var(--ice-s);
    }}

    .btn-primary {{
      background: var(--ice);
      border-color: var(--ice);
      color: #fff;
      box-shadow: 0 2px 8px rgba(10, 134, 194, 0.25);
    }}

    .btn-primary:hover {{
      opacity: 0.92;
      color: #fff;
      transform: translateY(-1px);
    }}

    .btn-shuffle {{
      background: var(--violet-s);
      color: var(--violet);
      border-color: rgba(109, 40, 217, 0.3);
    }}

    .btn-shuffle:hover {{
      background: var(--violet);
      color: #fff;
      border-color: var(--violet);
    }}

    /* Hero Section matching Course Header */
    .hero {{
      text-align: center;
      max-width: 860px;
      margin: 0 auto 36px;
    }}

    .eyebrow {{
      font-family: var(--f-mono);
      font-size: 11px;
      font-weight: 700;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      color: var(--ice);
      margin-bottom: 10px;
    }}

    .hero h1 {{
      font-family: var(--f-head);
      font-size: 2.3rem;
      font-weight: 700;
      letter-spacing: -0.02em;
      line-height: 1.25;
      margin-bottom: 12px;
      color: var(--ink);
    }}

    .hero .thin {{
      font-weight: 300;
      color: var(--ink2);
    }}

    .hero .lead {{
      font-size: 15.5px;
      color: var(--ink2);
      line-height: 1.6;
    }}

    /* Reference Drawer (TOC Style) */
    .reference-section {{
      background: var(--card-solid);
      border: 1px solid var(--line);
      border-radius: 14px;
      box-shadow: 0 4px 20px rgba(11, 27, 43, 0.05);
      margin-bottom: 28px;
      overflow: hidden;
    }}

    .reference-header {{
      padding: 14px 20px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      cursor: pointer;
      user-select: none;
      background: var(--card-solid);
      transition: background 0.15s;
    }}

    .reference-header:hover {{
      background: var(--ice-s);
    }}

    .reference-title {{
      font-family: var(--f-head);
      font-size: 16px;
      font-weight: 700;
      color: var(--ice);
      display: flex;
      align-items: center;
      gap: 8px;
    }}

    .reference-content {{
      padding: 24px;
      display: none;
      border-top: 1px solid var(--line);
      background: var(--card-solid);
    }}

    .reference-content.open {{
      display: block;
    }}

    .grid-2 {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
      gap: 18px;
      margin-bottom: 18px;
    }}

    .ref-card {{
      background: var(--bg);
      border: 1px solid var(--line);
      border-radius: 10px;
      padding: 16px;
    }}

    .ref-card h4 {{
      font-family: var(--f-head);
      font-size: 15px;
      font-weight: 700;
      color: var(--ink);
      margin-bottom: 6px;
    }}

    .ref-card p {{
      font-size: 13.5px;
      color: var(--ink2);
      line-height: 1.55;
    }}

    .cheat-table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 13px;
      margin-top: 12px;
    }}

    .cheat-table th, .cheat-table td {{
      padding: 9px 12px;
      text-align: left;
      border-bottom: 1px solid var(--line);
    }}

    .cheat-table th {{
      font-family: var(--f-mono);
      font-size: 11px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: var(--ice);
      background: var(--ice-s);
    }}

    .cheat-table code {{
      font-family: var(--f-mono);
      font-size: 12px;
      color: var(--ice);
      background: var(--card2);
      padding: 2px 6px;
      border-radius: 4px;
      font-weight: 600;
    }}

    /* Filter & Controls Bar (Identical to classic.html filter-bar) */
    .filter-bar {{
      background: var(--card-solid);
      border: 1px solid var(--line);
      border-radius: 14px;
      padding: 9px 14px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px 12px;
      box-shadow: 0 4px 20px rgba(11, 27, 43, 0.05);
      margin-bottom: 22px;
    }}

    .filter-left {{
      display: flex;
      align-items: center;
      gap: 10px;
      flex: 1;
      min-width: 320px;
    }}

    .filter-input {{
      font-family: var(--f-mono);
      font-size: 11.5px;
      padding: 6px 12px;
      border-radius: 8px;
      border: 1px solid var(--line2);
      background: var(--bg);
      color: var(--ink);
      outline: none;
      flex: 1;
      max-width: 280px;
      transition: all 0.15s;
    }}

    .filter-input:focus {{
      border-color: var(--ice);
      background: var(--card-solid);
      box-shadow: 0 0 0 3px var(--ice-s);
    }}

    .filter-select {{
      font-family: var(--f-mono);
      font-size: 11.5px;
      padding: 6px 10px;
      border-radius: 8px;
      border: 1px solid var(--line2);
      background: var(--bg);
      color: var(--ink);
      outline: none;
      cursor: pointer;
    }}

    .filter-right {{
      display: flex;
      align-items: center;
      gap: 8px;
    }}

    /* Sub-bar / Pagination bar */
    .meta-bar {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 20px;
      padding: 0 4px;
      font-family: var(--f-mono);
      font-size: 12px;
      color: var(--ink3);
    }}

    .page-controls {{
      display: flex;
      align-items: center;
      gap: 6px;
    }}

    .page-btn {{
      font-family: var(--f-mono);
      font-size: 11px;
      padding: 4px 10px;
      border-radius: 6px;
      border: 1px solid var(--line2);
      background: var(--card-solid);
      color: var(--ink);
      cursor: pointer;
      font-weight: 600;
    }}

    .page-btn:hover:not(:disabled) {{
      border-color: var(--ice);
      color: var(--ice);
      background: var(--ice-s);
    }}

    .page-btn:disabled {{
      opacity: 0.45;
      cursor: not-allowed;
    }}

    /* Question Cards */
    .question-list {{
      display: flex;
      flex-direction: column;
      gap: 18px;
    }}

    .q-card {{
      background: var(--card-solid);
      border: 1px solid var(--line);
      border-radius: 14px;
      padding: 22px 24px;
      box-shadow: 0 4px 20px rgba(11, 27, 43, 0.05);
      transition: all 0.15s;
      position: relative;
    }}

    .q-card:hover {{
      border-color: var(--ice);
      box-shadow: 0 8px 24px rgba(11, 27, 43, 0.08);
    }}

    .q-head {{
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      margin-bottom: 12px;
    }}

    .q-meta {{
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }}

    .q-num {{
      font-family: var(--f-mono);
      font-size: 11px;
      font-weight: 700;
      color: var(--ice);
      background: var(--ice-s);
      border: 1px solid rgba(10, 134, 194, 0.25);
      padding: 2px 7px;
      border-radius: 5px;
    }}

    .q-tag {{
      font-family: var(--f-mono);
      font-size: 10.5px;
      font-weight: 600;
      padding: 2px 8px;
      border-radius: 99px;
      background: var(--teal-s);
      color: var(--teal);
      border: 1px solid rgba(11, 138, 106, 0.3);
    }}

    .q-custom {{
      font-family: var(--f-mono);
      font-size: 10.5px;
      font-weight: 600;
      padding: 2px 8px;
      border-radius: 99px;
      background: var(--amber-s);
      color: var(--amber);
      border: 1px solid rgba(184, 111, 0, 0.3);
    }}

    .q-title {{
      font-family: var(--f-head);
      font-size: 18px;
      font-weight: 700;
      color: var(--ink);
      line-height: 1.4;
      margin-top: 6px;
    }}

    .q-prompt-box {{
      background: var(--card2);
      border-left: 3px solid var(--ice);
      padding: 12px 16px;
      border-radius: 0 8px 8px 0;
      font-size: 14.5px;
      color: var(--ink);
      margin-bottom: 16px;
      line-height: 1.55;
    }}

    .q-prompt-box strong {{
      font-family: var(--f-mono);
      font-size: 12px;
      color: var(--ink2);
      text-transform: uppercase;
      letter-spacing: 0.04em;
    }}

    .card-footer-row {{
      display: flex;
      justify-content: space-between;
      align-items: center;
    }}

    .btn-toggle {{
      font-family: var(--f-mono);
      font-size: 11.5px;
      font-weight: 600;
      padding: 6px 14px;
      border-radius: 99px;
      background: var(--ice-s);
      color: var(--ice);
      border: 1px solid rgba(10, 134, 194, 0.3);
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: all 0.15s;
    }}

    .btn-toggle:hover {{
      background: var(--ice);
      color: #fff;
    }}

    .btn-delete {{
      font-family: var(--f-mono);
      font-size: 11px;
      color: var(--red);
      background: transparent;
      border: none;
      cursor: pointer;
      padding: 4px 8px;
      border-radius: 4px;
    }}

    .btn-delete:hover {{
      background: var(--red-s);
    }}

    /* Solution Box */
    .solution-panel {{
      margin-top: 18px;
      padding-top: 18px;
      border-top: 1px dashed var(--line2);
      display: none;
    }}

    .solution-panel.visible {{
      display: block;
    }}

    .section-box {{
      background: var(--bg);
      border: 1px solid var(--line);
      border-radius: 9px;
      padding: 14px;
      margin-bottom: 14px;
    }}

    .section-label {{
      font-family: var(--f-mono);
      font-size: 11px;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      margin-bottom: 8px;
      display: flex;
      align-items: center;
      gap: 6px;
    }}

    .lbl-clues {{ color: var(--amber); }}
    .lbl-trigger {{ color: var(--violet); }}
    .lbl-sql {{ color: var(--teal); }}
    .lbl-explain {{ color: var(--ice); }}

    .clue-list {{
      list-style: none;
      display: flex;
      flex-direction: column;
      gap: 6px;
    }}

    .clue-item {{
      display: flex;
      align-items: baseline;
      gap: 8px;
      font-size: 13.5px;
    }}

    .clue-phrase {{
      font-weight: 600;
      color: var(--ink);
      background: var(--card-solid);
      border: 1px solid var(--line);
      padding: 2px 7px;
      border-radius: 4px;
    }}

    .clue-arrow {{
      color: var(--ink3);
      font-family: var(--f-mono);
    }}

    .clue-action {{
      color: var(--ice);
      font-family: var(--f-mono);
      font-size: 12.5px;
      font-weight: 600;
    }}

    .trigger-text {{
      font-size: 13.5px;
      color: var(--ink2);
      line-height: 1.55;
    }}

    /* SQL Code Wrapper */
    .sql-wrapper {{
      position: relative;
      margin-bottom: 14px;
    }}

    .sql-code {{
      font-family: var(--f-mono);
      font-size: 13.5px;
      background: #07111C;
      color: #E5EDF5;
      border: 1px solid var(--line);
      border-radius: 9px;
      padding: 16px;
      overflow-x: auto;
      line-height: 1.6;
      white-space: pre;
    }}

    .copy-btn {{
      position: absolute;
      top: 10px;
      right: 10px;
      font-family: var(--f-mono);
      font-size: 10.5px;
      font-weight: 600;
      background: rgba(255, 255, 255, 0.12);
      border: 1px solid rgba(255, 255, 255, 0.2);
      color: #E5EDF5;
      padding: 4px 9px;
      border-radius: 5px;
      cursor: pointer;
      transition: all 0.15s;
    }}

    .copy-btn:hover {{
      background: var(--ice);
      color: #fff;
    }}

    .explain-text {{
      font-size: 13.5px;
      color: var(--ink2);
      line-height: 1.6;
    }}

    /* Empty state */
    .empty-state {{
      text-align: center;
      padding: 48px;
      color: var(--ink3);
      background: var(--card-solid);
      border: 1px dashed var(--line2);
      border-radius: 14px;
    }}

    /* Modal */
    .modal-backdrop {{
      position: fixed;
      inset: 0;
      background: rgba(11, 27, 43, 0.65);
      backdrop-filter: blur(4px);
      display: none;
      align-items: center;
      justify-content: center;
      z-index: 1000;
      padding: 16px;
    }}

    .modal-backdrop.open {{
      display: flex;
    }}

    .modal-panel {{
      background: var(--card-solid);
      border: 1px solid var(--line2);
      border-radius: 16px;
      width: 100%;
      max-width: 620px;
      max-height: 90vh;
      overflow-y: auto;
      padding: 26px;
      box-shadow: 0 20px 50px rgba(11, 27, 43, 0.25);
    }}

    .modal-head {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 18px;
      border-bottom: 1px solid var(--line);
      padding-bottom: 10px;
    }}

    .modal-head h3 {{
      font-family: var(--f-head);
      font-size: 19px;
      color: var(--ink);
    }}

    .close-x {{
      background: transparent;
      border: none;
      font-size: 1.4rem;
      color: var(--ink3);
      cursor: pointer;
    }}

    .close-x:hover {{
      color: var(--ink);
    }}

    .field-group {{
      margin-bottom: 14px;
    }}

    .field-group label {{
      display: block;
      font-family: var(--f-mono);
      font-size: 11.5px;
      font-weight: 600;
      color: var(--ink2);
      margin-bottom: 5px;
    }}

    .field-ctrl {{
      width: 100%;
      background: var(--bg);
      border: 1px solid var(--line2);
      border-radius: 8px;
      color: var(--ink);
      padding: 9px 12px;
      font-family: var(--f-body);
      font-size: 14px;
      outline: none;
    }}

    .field-ctrl:focus {{
      border-color: var(--ice);
      background: var(--card-solid);
      box-shadow: 0 0 0 3px var(--ice-s);
    }}

    textarea.field-ctrl {{
      resize: vertical;
      min-height: 75px;
    }}

    textarea.code-style {{
      font-family: var(--f-mono);
      font-size: 12.5px;
    }}

    /* Toast */
    .toast {{
      position: fixed;
      bottom: 24px;
      right: 24px;
      background: var(--ink);
      color: var(--bg);
      padding: 10px 18px;
      border-radius: 8px;
      font-family: var(--f-mono);
      font-size: 12px;
      font-weight: 600;
      box-shadow: 0 8px 24px rgba(11, 27, 43, 0.25);
      display: none;
      z-index: 2000;
    }}

    @media (max-width: 768px) {{
      .topbar {{ padding: 10px 16px; }}
      .container {{ padding: 0 16px; }}
      .hero h1 {{ font-size: 1.8rem; }}
      .filter-bar {{ flex-direction: column; align-items: stretch; }}
      .filter-left {{ min-width: auto; flex-direction: column; }}
      .filter-input {{ max-width: none; width: 100%; }}
      .filter-right {{ justify-content: flex-start; flex-wrap: wrap; }}
    }}
  </style>
</head>
<body data-theme="light">

  <!-- Top Sticky Navigation -->
  <header class="topbar">
    <div class="topbar-left">
      <a href="classic.html" class="back-btn">← Course Home</a>
      <span style="color:var(--ink3); font-family:var(--f-mono)">/</span>
      <span class="brand-title">SQL CLUES DECK</span>
    </div>
    <div class="topbar-right">
      <button class="btn" onclick="toggleTheme()" id="themeBtn">🌓 Theme</button>
      <button class="btn btn-primary" onclick="openAddModal()">➕ Add Question</button>
    </div>
  </header>

  <div class="container">

    <!-- Hero Section -->
    <div class="hero">
      <div class="eyebrow">ACTIVE RECALL · 215+ CURATED INTERVIEW PROBLEMS</div>
      <h1>Translate English Clues to SQL<br><span class="thin">before writing any code.</span></h1>
      <p class="lead">
        Master Window Functions, WHERE vs. HAVING, CTEs, Gaps &amp; Islands, and Cohorts. Test yourself with <strong>Show/Hide answers</strong>, practice in random order with <strong>Shuffle mode</strong>, and add custom interview questions.
      </p>
    </div>

    <!-- Reference Section (TOC Style) -->
    <div class="reference-section">
      <div class="reference-header" onclick="toggleReference()">
        <div class="reference-title">
          <span>📖 Quick Reference: The 3 Mental Triggers &amp; Keyword-to-Clause Map</span>
        </div>
        <span id="ref-toggle-icon" style="font-family:var(--f-mono); font-size:12px; color:var(--ice); font-weight:700;">▼ Expand Cheat Sheet</span>
      </div>
      <div class="reference-content" id="ref-content">
        <div class="grid-2">
          <div class="ref-card">
            <h4>⚡ 1. WHERE vs. HAVING (Timing)</h4>
            <p>
              <strong>WHERE:</strong> Row-level filter evaluated on raw table rows <em>before</em> grouping (e.g. <code>salary &gt; 50000</code>).<br>
              <strong>HAVING:</strong> Group-level filter evaluated on aggregated metrics <em>after</em> grouping (e.g. <code>COUNT(emp_id) &gt; 5</code>).
            </p>
          </div>
          <div class="ref-card">
            <h4>⚡ 2. GROUP BY vs. Window Functions (OVER)</h4>
            <p>
              <strong>GROUP BY:</strong> Squashes rows together (collapses 10 rows into 1 summary record per group).<br>
              <strong>Window Function:</strong> Preserves row identity while attaching a calculation, running total, or rank alongside each row.
            </p>
          </div>
          <div class="ref-card">
            <h4>⚡ 3. CTEs / WITH (Two-Step Sentences)</h4>
            <p>
              Whenever a prompt sounds like a two-step sentence (e.g. <em>"Find users who spent more than the average user"</em>), compute the second part first inside a <code>WITH</code> block, then query against it.
            </p>
          </div>
          <div class="ref-card">
            <h4>⚡ 4. SQL Order of Execution</h4>
            <p style="font-family:var(--f-mono); font-size:12px; color:var(--ice);">
              FROM &rarr; ON &rarr; JOIN &rarr; WHERE &rarr; GROUP BY &rarr; HAVING &rarr; SELECT &rarr; WINDOW &rarr; DISTINCT &rarr; ORDER BY &rarr; LIMIT
            </p>
          </div>
        </div>

        <table class="cheat-table">
          <thead>
            <tr>
              <th>Clue in the Question</th>
              <th>SQL Tool to Use</th>
              <th>Mental Action</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>"Find / Show / List..."</td>
              <td><code>SELECT</code></td>
              <td>Columns to project in final output</td>
            </tr>
            <tr>
              <td>"From the X table..."</td>
              <td><code>FROM</code></td>
              <td>Primary source table</td>
            </tr>
            <tr>
              <td>"Only / Where / Whose / During..."</td>
              <td><code>WHERE</code></td>
              <td>Row-level pre-filter</td>
            </tr>
            <tr>
              <td>"For each / Per / By [Category]..."</td>
              <td><code>GROUP BY</code></td>
              <td>Squashes rows by dimension</td>
            </tr>
            <tr>
              <td>"Total / Count / Average / Highest..."</td>
              <td><code>SUM, COUNT, AVG, MAX</code></td>
              <td>Aggregate computations</td>
            </tr>
            <tr>
              <td>"Filter the groups / Groups with..."</td>
              <td><code>HAVING</code></td>
              <td>Post-aggregation group filter</td>
            </tr>
            <tr>
              <td>"Rank / Top N per group / Compare to previous..."</td>
              <td><code>ROW_NUMBER, DENSE_RANK, LAG</code></td>
              <td>Window calculation preserving row identity</td>
            </tr>
            <tr>
              <td>"Combine data from A and B..."</td>
              <td><code>JOIN</code> / <code>INNER JOIN</code></td>
              <td>Relational matches</td>
            </tr>
            <tr>
              <td>"Include all from A even if no match in B..."</td>
              <td><code>LEFT JOIN ... IS NULL</code></td>
              <td>Unmatched outer join checks</td>
            </tr>
            <tr>
              <td>"Highest / Lowest / Top 5 overall..."</td>
              <td><code>ORDER BY + LIMIT</code></td>
              <td>Global sort and slice</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- Filter & Controls Bar -->
    <div class="filter-bar">
      <div class="filter-left">
        <input type="text" id="searchInput" class="filter-input" placeholder="Search prompts, clues, SQL…" oninput="onSearchOrFilterChange()">
        <select id="tagFilter" class="filter-select" onchange="onSearchOrFilterChange()">
          <option value="ALL">All Categories (215+)</option>
          <option value="WHERE vs HAVING">WHERE vs HAVING</option>
          <option value="Ranking & Top N">Ranking & Top N</option>
          <option value="Window Functions">Window Functions</option>
          <option value="CTE / Subquery">CTE / Subquery</option>
          <option value="JOIN & Outer Joins">JOIN & Outer Joins</option>
          <option value="Deduplication">Deduplication</option>
          <option value="Gaps & Islands">Gaps & Islands</option>
          <option value="Pivoting & CASE WHEN">Pivoting & CASE WHEN</option>
          <option value="Data Warehousing">Data Warehousing</option>
        </select>
      </div>
      <div class="filter-right">
        <button class="btn btn-shuffle" onclick="shuffleQuestions()" title="Shuffle questions in random order">🔀 Shuffle Deck</button>
        <button class="btn" onclick="resetOrder()" title="Restore standard order">↺ Reset</button>
        <button class="btn" id="toggleAllBtn" onclick="toggleAllAnswers()">👁️ Show All</button>
      </div>
    </div>

    <!-- Meta / Pagination Bar -->
    <div class="meta-bar">
      <span id="deckSummary">Showing 1-20 of 215 Questions</span>
      <div class="page-controls">
        <span style="font-size:11px; margin-right:6px;">Per page:</span>
        <select id="pageSizeSelect" class="filter-select" style="padding:2px 6px; font-size:11px; margin-right:8px;" onchange="changePageSize()">
          <option value="20">20</option>
          <option value="50">50</option>
          <option value="100">100</option>
          <option value="ALL">All (215+)</option>
        </select>
        <button class="page-btn" id="prevPageBtn" onclick="prevPage()">◀ Prev</button>
        <span id="pageNumberDisplay" style="color:var(--ink); font-weight:700; padding:0 4px;">Page 1 / 11</span>
        <button class="page-btn" id="nextPageBtn" onclick="nextPage()">Next ▶</button>
      </div>
    </div>

    <!-- Question Cards Container -->
    <div class="question-list" id="questionContainer">
      <!-- Rendered dynamically -->
    </div>

  </div>

  <!-- Modal for Adding Custom Question -->
  <div class="modal-backdrop" id="addModal">
    <div class="modal-panel">
      <div class="modal-head">
        <h3>➕ Add Custom SQL Question</h3>
        <button class="close-x" onclick="closeAddModal()">&times;</button>
      </div>
      <form id="addQuestionForm" onsubmit="handleFormSubmit(event)">
        <div class="field-group">
          <label for="qTitle">Problem Title</label>
          <input type="text" id="qTitle" class="field-ctrl" placeholder="e.g. Find 2nd Highest Salary per Dept" required>
        </div>

        <div class="field-group">
          <label for="qCategory">Category / Concept</label>
          <select id="qCategory" class="field-ctrl" required>
            <option value="WHERE vs HAVING">WHERE vs HAVING</option>
            <option value="Ranking & Top N">Ranking & Top N</option>
            <option value="Window Functions">Window Functions</option>
            <option value="CTE / Subquery">CTE / Subquery</option>
            <option value="JOIN & Outer Joins">JOIN & Outer Joins</option>
            <option value="Deduplication">Deduplication</option>
            <option value="Gaps & Islands">Gaps & Islands</option>
            <option value="Pivoting & CASE WHEN">Pivoting & CASE WHEN</option>
            <option value="Data Warehousing">Data Warehousing</option>
          </select>
        </div>

        <div class="field-group">
          <label for="qPrompt">Prompt / English Question</label>
          <textarea id="qPrompt" class="field-ctrl" placeholder="e.g. Write a query to find departments where..." required></textarea>
        </div>

        <div class="field-group">
          <label for="qClues">Clue Breakdown (One clue per line: "Phrase" -> SQL Clause)</label>
          <textarea id="qClues" class="field-ctrl code-style" placeholder='"Per Department" -> GROUP BY department&#10;"Hired after 2021" -> WHERE hire_date > 2021&#10;"Average salary > 80k" -> HAVING AVG(salary) > 80000'></textarea>
        </div>

        <div class="field-group">
          <label for="qTrigger">Applied Mental Trigger</label>
          <textarea id="qTrigger" class="field-ctrl" placeholder="e.g. Use WHERE before grouping for single row check, then HAVING for post-aggregation threshold."></textarea>
        </div>

        <div class="field-group">
          <label for="qSQL">SQL Solution</label>
          <textarea id="qSQL" class="field-ctrl code-style" rows="5" placeholder="SELECT ...&#10;FROM ...&#10;WHERE ..." required></textarea>
        </div>

        <div class="field-group">
          <label for="qExplain">Explanation &amp; Order of Execution</label>
          <textarea id="qExplain" class="field-ctrl" placeholder="Walk through how SQL executes this query step by step..."></textarea>
        </div>

        <div style="display:flex; justify-content:flex-end; gap:8px; margin-top:20px;">
          <button type="button" class="btn" onclick="closeAddModal()">Cancel</button>
          <button type="submit" class="btn btn-primary">Save to Practice Deck</button>
        </div>
      </form>
    </div>
  </div>

  <!-- Toast -->
  <div class="toast" id="toastNotice">Notification</div>

  <script>
  const defaultQuestions = {json_data_str};

  const STORAGE_KEY = 'sql_clue_questions_deck_v2';
  let allQuestions = [];
  let displayedQuestions = [];
  let currentPage = 1;
  let pageSize = 20;
  let allAnswersVisible = false;

  function initDeck() {{
    const stored = localStorage.getItem(STORAGE_KEY);
    if (stored) {{
      try {{
        const customItems = JSON.parse(stored);
        const customOnly = customItems.filter(item => item.id > 10000);
        allQuestions = [...customOnly, ...defaultQuestions];
      }} catch(e) {{
        allQuestions = [...defaultQuestions];
      }}
    }} else {{
      allQuestions = [...defaultQuestions];
    }}
    displayedQuestions = [...allQuestions];

    // Theme sync with classic.html theme key
    const savedTheme = localStorage.getItem('sf-index-theme') || localStorage.getItem('sf_theme') || 'light';
    document.body.setAttribute('data-theme', savedTheme);

    applyFiltersAndPagination();
  }}

  function saveCustomQuestions() {{
    const customOnly = allQuestions.filter(item => item.id > 10000);
    localStorage.setItem(STORAGE_KEY, JSON.stringify(customOnly));
  }}

  function onSearchOrFilterChange() {{
    currentPage = 1;
    applyFiltersAndPagination();
  }}

  function applyFiltersAndPagination() {{
    const searchTerm = document.getElementById('searchInput').value.toLowerCase().trim();
    const categoryFilter = document.getElementById('tagFilter').value;

    const filtered = displayedQuestions.filter(q => {{
      const matchesSearch = 
        q.title.toLowerCase().includes(searchTerm) ||
        q.prompt.toLowerCase().includes(searchTerm) ||
        q.trigger.toLowerCase().includes(searchTerm) ||
        q.sql.toLowerCase().includes(searchTerm);

      const matchesCategory = (categoryFilter === 'ALL') || (q.category === categoryFilter);

      return matchesSearch && matchesCategory;
    }});

    const total = filtered.length;
    let startIdx = 0;
    let endIdx = total;
    let totalPages = 1;

    if (pageSize !== 'ALL') {{
      const size = parseInt(pageSize, 10);
      totalPages = Math.max(1, Math.ceil(total / size));
      if (currentPage > totalPages) currentPage = totalPages;
      startIdx = (currentPage - 1) * size;
      endIdx = Math.min(startIdx + size, total);
    }}

    document.getElementById('deckSummary').textContent = total > 0 
      ? `Showing ${{startIdx + 1}}-${{endIdx}} of ${{total}} Questions` 
      : 'No matching questions found';

    document.getElementById('pageNumberDisplay').textContent = `Page ${{currentPage}} / ${{totalPages}}`;
    document.getElementById('prevPageBtn').disabled = (currentPage <= 1);
    document.getElementById('nextPageBtn').disabled = (currentPage >= totalPages || pageSize === 'ALL');

    const pageItems = (pageSize === 'ALL') ? filtered : filtered.slice(startIdx, endIdx);
    renderQuestionCards(pageItems);
  }}

  function renderQuestionCards(items) {{
    const container = document.getElementById('questionContainer');

    if (items.length === 0) {{
      container.innerHTML = `
        <div class="empty-state">
          <h3 style="font-family:var(--f-head); font-size:18px; margin-bottom:6px;">No matching questions found</h3>
          <p style="font-size:13.5px; color:var(--ink2);">Try adjusting your search or select "All Categories".</p>
        </div>
      `;
      return;
    }}

    container.innerHTML = items.map((q, idx) => {{
      const isCustom = q.id > 10000;

      const clueRows = Array.isArray(q.clues) 
        ? q.clues.map(c => `
            <li class="clue-item">
              <span class="clue-phrase">${{escapeHtml(c.phrase)}}</span>
              <span class="clue-arrow">&rarr;</span>
              <span class="clue-action">${{escapeHtml(c.action)}}</span>
            </li>
          `).join('')
        : `<li class="clue-item"><span class="clue-action">${{escapeHtml(q.clues)}}</span></li>`;

      return `
        <div class="q-card" id="card-${{q.id}}">
          <div class="q-head">
            <div>
              <div class="q-meta">
                <span class="q-num">Q${{q.id}}</span>
                <span class="q-tag">${{escapeHtml(q.category)}}</span>
                ${{isCustom ? '<span class="q-custom">Custom</span>' : ''}}
              </div>
              <h2 class="q-title">${{escapeHtml(q.title)}}</h2>
            </div>
            ${{isCustom ? `<button class="btn-delete" title="Delete custom question" onclick="deleteQuestion(${{q.id}})">🗑️ Delete</button>` : ''}}
          </div>

          <div class="q-prompt-box">
            <strong>Prompt:</strong> ${{escapeHtml(q.prompt)}}
          </div>

          <div class="card-footer-row">
            <button class="btn-toggle" onclick="toggleAnswer(${{q.id}})">
              <span id="btn-icon-${{q.id}}">👁️</span>
              <span id="btn-text-${{q.id}}">Show Solution &amp; Clues</span>
            </button>
          </div>

          <div class="solution-panel" id="solution-${{q.id}}">
            
            <div class="section-box">
              <div class="section-label lbl-clues">🧩 Clue Breakdown (English &rarr; SQL)</div>
              <ul class="clue-list">
                ${{clueRows}}
              </ul>
            </div>

            <div class="section-box">
              <div class="section-label lbl-trigger">⚡ Applied Mental Trigger</div>
              <div class="trigger-text">${{escapeHtml(q.trigger)}}</div>
            </div>

            <div class="sql-wrapper">
              <div class="section-label lbl-sql">💻 SQL Solution</div>
              <button class="copy-btn" onclick="copySQL(${{q.id}}, event)">📋 Copy SQL</button>
              <pre class="sql-code" id="sql-${{q.id}}">${{escapeHtml(q.sql)}}</pre>
            </div>

            <div class="section-box">
              <div class="section-label lbl-explain">💡 Order of Execution &amp; Logic</div>
              <div class="explain-text" style="white-space: pre-line;">${{escapeHtml(q.explanation)}}</div>
            </div>

          </div>
        </div>
      `;
    }}).join('');

    if (allAnswersVisible) {{
      document.querySelectorAll('.solution-panel').forEach(el => el.classList.add('visible'));
    }}
  }}

  function shuffleQuestions() {{
    for (let i = displayedQuestions.length - 1; i > 0; i--) {{
      const j = Math.floor(Math.random() * (i + 1));
      [displayedQuestions[i], displayedQuestions[j]] = [displayedQuestions[j], displayedQuestions[i]];
    }}
    currentPage = 1;
    applyFiltersAndPagination();
    showToast("🔀 Questions shuffled randomly!");
  }}

  function resetOrder() {{
    displayedQuestions = [...allQuestions];
    currentPage = 1;
    applyFiltersAndPagination();
    showToast("↺ Restored standard order.");
  }}

  function prevPage() {{
    if (currentPage > 1) {{
      currentPage--;
      applyFiltersAndPagination();
      window.scrollTo({{ top: 340, behavior: 'smooth' }});
    }}
  }}

  function nextPage() {{
    currentPage++;
    applyFiltersAndPagination();
    window.scrollTo({{ top: 340, behavior: 'smooth' }});
  }}

  function changePageSize() {{
    pageSize = document.getElementById('pageSizeSelect').value;
    currentPage = 1;
    applyFiltersAndPagination();
  }}

  function toggleAnswer(id) {{
    const sol = document.getElementById(`solution-${{id}}`);
    const btnText = document.getElementById(`btn-text-${{id}}`);
    const btnIcon = document.getElementById(`btn-icon-${{id}}`);

    if (!sol) return;

    if (sol.classList.contains('visible')) {{
      sol.classList.remove('visible');
      if (btnText) btnText.textContent = 'Show Solution & Clues';
      if (btnIcon) btnIcon.textContent = '👁️';
    }} else {{
      sol.classList.add('visible');
      if (btnText) btnText.textContent = 'Hide Solution';
      if (btnIcon) btnIcon.textContent = '🙈';
    }}
  }}

  function toggleAllAnswers() {{
    allAnswersVisible = !allAnswersVisible;
    const solutions = document.querySelectorAll('.solution-panel');
    const btn = document.getElementById('toggleAllBtn');

    solutions.forEach(sol => {{
      const id = sol.id.replace('solution-', '');
      const btnText = document.getElementById(`btn-text-${{id}}`);
      const btnIcon = document.getElementById(`btn-icon-${{id}}`);

      if (allAnswersVisible) {{
        sol.classList.add('visible');
        if (btnText) btnText.textContent = 'Hide Solution';
        if (btnIcon) btnIcon.textContent = '🙈';
      }} else {{
        sol.classList.remove('visible');
        if (btnText) btnText.textContent = 'Show Solution & Clues';
        if (btnIcon) btnIcon.textContent = '👁️';
      }}
    }});

    btn.innerHTML = allAnswersVisible ? '🙈 Hide All' : '👁️ Show All';
  }}

  function toggleReference() {{
    const content = document.getElementById('ref-content');
    const icon = document.getElementById('ref-toggle-icon');
    if (content.classList.contains('open')) {{
      content.classList.remove('open');
      icon.textContent = '▼ Expand Cheat Sheet';
    }} else {{
      content.classList.add('open');
      icon.textContent = '▲ Collapse Cheat Sheet';
    }}
  }}

  function toggleTheme() {{
    const body = document.body;
    const isDark = body.getAttribute('data-theme') === 'dark';
    const nextTheme = isDark ? 'light' : 'dark';
    body.setAttribute('data-theme', nextTheme);
    localStorage.setItem('sf-index-theme', nextTheme);
    localStorage.setItem('sf_theme', nextTheme);
  }}

  function copySQL(id, event) {{
    const codeEl = document.getElementById(`sql-${{id}}`);
    if (!codeEl) return;
    navigator.clipboard.writeText(codeEl.textContent).then(() => {{
      const btn = event.target;
      const oldText = btn.textContent;
      btn.textContent = '✓ Copied!';
      setTimeout(() => {{ btn.textContent = oldText; }}, 1500);
    }});
  }}

  function showToast(msg) {{
    const toast = document.getElementById('toastNotice');
    toast.textContent = msg;
    toast.style.display = 'block';
    setTimeout(() => {{ toast.style.display = 'none'; }}, 2500);
  }}

  function openAddModal() {{
    document.getElementById('addModal').classList.add('open');
  }}

  function closeAddModal() {{
    document.getElementById('addModal').classList.remove('open');
    document.getElementById('addQuestionForm').reset();
  }}

  function handleFormSubmit(e) {{
    e.preventDefault();

    const title = document.getElementById('qTitle').value.trim();
    const category = document.getElementById('qCategory').value;
    const prompt = document.getElementById('qPrompt').value.trim();
    const rawClues = document.getElementById('qClues').value.trim();
    const trigger = document.getElementById('qTrigger').value.trim();
    const sql = document.getElementById('qSQL').value.trim();
    const explain = document.getElementById('qExplain').value.trim();

    const parsedClues = rawClues.split('\\n')
      .map(line => line.trim())
      .filter(line => line.length > 0)
      .map(line => {{
        const parts = line.split('->');
        if (parts.length >= 2) {{
          return {{ phrase: parts[0].trim(), action: parts.slice(1).join('->').trim() }};
        }}
        return {{ phrase: line, action: 'Direct translation' }};
      }});

    const newQuestion = {{
      id: Date.now(),
      title,
      category,
      prompt,
      clues: parsedClues.length > 0 ? parsedClues : [{{ phrase: 'Direct translation', action: 'Standard SQL query' }}],
      trigger: trigger || 'Applied the core mental triggers.',
      sql,
      explanation: explain || 'Evaluates according to standard SQL order of execution.'
    }};

    allQuestions.unshift(newQuestion);
    displayedQuestions.unshift(newQuestion);
    saveCustomQuestions();
    closeAddModal();
    currentPage = 1;
    applyFiltersAndPagination();
    showToast("✓ Custom question added!");

    setTimeout(() => {{
      const newCard = document.getElementById(`card-${{newQuestion.id}}`);
      if (newCard) {{
        newCard.scrollIntoView({{ behavior: 'smooth', block: 'center' }});
        toggleAnswer(newQuestion.id);
      }}
    }}, 150);
  }}

  function deleteQuestion(id) {{
    if (confirm("Delete this custom question?")) {{
      allQuestions = allQuestions.filter(q => q.id !== id);
      displayedQuestions = displayedQuestions.filter(q => q.id !== id);
      saveCustomQuestions();
      applyFiltersAndPagination();
      showToast("Question deleted.");
    }}
  }}

  function escapeHtml(str) {{
    if (!str) return '';
    return String(str)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#039;');
  }}

  window.addEventListener('DOMContentLoaded', initDeck);
  </script>

</body>
</html>
"""

with open('sql_clues_interview_deck.html', 'w') as f:
    f.write(html_content)

print("Generated sql_clues_interview_deck.html with 100% matching course design system!")
