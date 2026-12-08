"""
Quadrilateral Area Calculator
Run:
    pip install -r requirements.txt
    python app.py
Then open http://127.0.0.1:5000
"""

from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = r"""
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Quadrilateral Area Calculator</title>
  <style>
    :root {
      --ink: #182235; --muted: #667085; --line: #e5eaf1;
      --blue: #315efb; --blue-dark: #2348d8; --pale: #eef2ff;
      --surface: #ffffff; --bg: #f4f7fb; --green: #087a55;
      --shadow: 0 12px 34px rgba(24, 34, 53, .07);
    }
    * { box-sizing: border-box; }
    body {
      margin: 0; padding: 32px 18px 48px; background: var(--bg);
      color: var(--ink); font-family: Inter, ui-sans-serif, system-ui, -apple-system,
      BlinkMacSystemFont, "Segoe UI", sans-serif;
    }
    .wrap { max-width: 1060px; margin: 0 auto; }
    header { margin: 0 0 25px; }
    .eyebrow { color: var(--blue); font-size: .76rem; font-weight: 800; letter-spacing: .12em; text-transform: uppercase; }
    h1 { margin: 8px 0 7px; font-size: clamp(1.7rem, 4vw, 2.45rem); letter-spacing: -.04em; }
    .subtitle { color: var(--muted); margin: 0; line-height: 1.55; }
    .layout { display: grid; grid-template-columns: 1.05fr .95fr; gap: 20px; align-items: start; }
    .card { background: var(--surface); border: 1px solid var(--line); border-radius: 20px; box-shadow: var(--shadow); padding: 24px; }
    .section-title { margin: 0 0 15px; font-size: 1rem; font-weight: 750; }
    .shapes { display: grid; grid-template-columns: repeat(4, 1fr); gap: 9px; margin-bottom: 24px; }
    .shape-btn {
      border: 1px solid var(--line); background: white; color: var(--ink);
      border-radius: 13px; padding: 12px 5px 10px; cursor: pointer;
      font: inherit; transition: .18s ease; min-width: 0;
    }
    .shape-btn:hover { border-color: #aab9ff; background: #fafbff; }
    .shape-btn.active { border-color: var(--blue); background: var(--pale); color: var(--blue-dark); box-shadow: inset 0 0 0 1px var(--blue); }
    .shape-icon { display: block; font-size: 1.35rem; margin-bottom: 6px; line-height: 1; }
    .shape-name { font-size: .78rem; font-weight: 700; }
    .fields { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
    .field label { display: block; margin-bottom: 7px; color: #465166; font-size: .86rem; font-weight: 650; }
    .field input, select {
      width: 100%; height: 47px; border: 1px solid #d9e0ea; border-radius: 11px;
      padding: 0 13px; background: #fff; color: var(--ink); font: inherit; outline: none;
    }
    .field input:focus, select:focus { border-color: var(--blue); box-shadow: 0 0 0 3px rgba(49,94,251,.12); }
    .field input.invalid { border-color: #dc5353; }
    .hint { min-height: 17px; margin-top: 5px; color: #c03939; font-size: .73rem; }
    .formula-box { margin-top: 21px; border-radius: 13px; padding: 14px 16px; background: #f7f9fc; border: 1px solid var(--line); }
    .formula-label { color: var(--muted); font-size: .75rem; font-weight: 700; text-transform: uppercase; letter-spacing: .07em; }
    .formula { margin-top: 5px; font-size: 1.1rem; font-weight: 750; }
    .actions { display: flex; gap: 10px; margin-top: 20px; }
    button.action { border: 0; border-radius: 11px; padding: 12px 18px; cursor: pointer; font: inherit; font-weight: 750; }
    .calculate { color: white; background: var(--blue); flex: 1; }
    .calculate:hover { background: var(--blue-dark); }
    .reset { background: #f0f2f6; color: #465166; }
    .right { display: grid; gap: 20px; }
    .diagram-card { min-height: 300px; }
    .diagram-wrap { min-height: 220px; display: flex; align-items: center; justify-content: center; }
    svg { width: 100%; max-width: 430px; height: auto; overflow: visible; }
    .shape-fill { fill: #e9efff; stroke: #315efb; stroke-width: 3; stroke-linejoin: round; }
    .dim { stroke: #64748b; stroke-width: 1.8; stroke-dasharray: 4 4; }
    .dim-label { fill: #334155; font-size: 15px; font-weight: 750; }
    .result-card { background: linear-gradient(135deg, #17264a, #263f7c); color: white; border: 0; }
    .result-card .section-title { color: #e4eaff; }
    .result-top { display: flex; justify-content: space-between; align-items: center; gap: 12px; }
    .result-top select { width: 104px; height: 39px; color: var(--ink); }
    .result-number { margin: 15px 0 3px; font-size: clamp(2rem, 5vw, 3rem); font-weight: 850; letter-spacing: -.04em; overflow-wrap: anywhere; }
    .unit-caption { color: #c4d0ef; font-size: .86rem; }
    .steps { border-top: 1px solid rgba(255,255,255,.18); margin-top: 19px; padding-top: 15px; }
    .steps-label { color: #c4d0ef; font-size: .75rem; text-transform: uppercase; letter-spacing: .08em; font-weight: 750; }
    .steps-text { margin-top: 8px; line-height: 1.6; font-size: .96rem; overflow-wrap: anywhere; }
    .note { color: var(--muted); font-size: .78rem; margin: 16px 2px 0; line-height: 1.5; }
    @media (max-width: 760px) {
      body { padding: 23px 13px 35px; }
      .layout { grid-template-columns: 1fr; }
      .card { padding: 19px; }
      .shapes { gap: 6px; }
      .shape-name { font-size: .7rem; }
    }
    @media (max-width: 390px) {
      .fields { grid-template-columns: 1fr; gap: 4px; }
      .shape-icon { font-size: 1.15rem; }
      .shape-btn { padding-left: 2px; padding-right: 2px; }
    }
  </style>
</head>
<body>
  <main class="wrap">
    <header>
      <div class="eyebrow">Geometry tools</div>
      <h1>Quadrilateral Area Calculator</h1>
      <p class="subtitle">Choose a shape, enter its measurements, and see the area with a clear worked calculation.</p>
    </header>

    <div class="layout">
      <section class="card">
        <h2 class="section-title">1. Choose a shape</h2>
        <div class="shapes" role="group" aria-label="Choose a quadrilateral">
          <button class="shape-btn active" data-shape="square" type="button"><span class="shape-icon">▢</span><span class="shape-name">Square</span></button>
          <button class="shape-btn" data-shape="rectangle" type="button"><span class="shape-icon">▭</span><span class="shape-name">Rectangle</span></button>
          <button class="shape-btn" data-shape="parallelogram" type="button"><span class="shape-icon">▱</span><span class="shape-name">Parallelogram</span></button>
          <button class="shape-btn" data-shape="trapezium" type="button"><span class="shape-icon">⏢</span><span class="shape-name">Trapezium</span></button>
        </div>

        <h2 class="section-title">2. Enter measurements</h2>
        <div class="fields" id="fields"></div>

        <div class="formula-box">
          <div class="formula-label">Area formula</div>
          <div class="formula" id="formula">A = a²</div>
        </div>
        <div class="actions">
          <button class="action calculate" id="calculate" type="button">Calculate area</button>
          <button class="action reset" id="reset" type="button">Clear</button>
        </div>
        <p class="note">Enter positive numbers only. The result updates as you type. Use the unit selector to change the displayed square unit.</p>
      </section>

      <div class="right">
        <section class="card diagram-card">
          <h2 class="section-title">Shape diagram</h2>
          <div class="diagram-wrap" id="diagram"></div>
        </section>

        <section class="card result-card" aria-live="polite">
          <div class="result-top">
            <h2 class="section-title" style="margin:0">Calculated area</h2>
            <select id="unit" aria-label="Area unit">
              <option value="cm²">cm²</option>
              <option value="m²">m²</option>
              <option value="in²">in²</option>
            </select>
          </div>
          <div class="result-number" id="result">—</div>
          <div class="unit-caption" id="unit-caption">Enter measurements to calculate</div>
          <div class="steps">
            <div class="steps-label">Step-by-step calculation</div>
            <div class="steps-text" id="steps">Your substituted formula will appear here.</div>
          </div>
        </section>
      </div>
    </div>
  </main>

<script>
(() => {
  // Shape definitions keep labels, formulas and required inputs in one place.
  const shapes = {
    square: {
      name: "Square", formula: "A = a²",
      inputs: [{id:"a", label:"Side (a)"}],
      calculate: v => v.a * v.a,
      steps: v => `${fmt(v.a)} × ${fmt(v.a)} = ${fmt(v.a*v.a)}`
    },
    rectangle: {
      name: "Rectangle", formula: "A = l × w",
      inputs: [{id:"l", label:"Length (l)"}, {id:"w", label:"Width (w)"}],
      calculate: v => v.l * v.w,
      steps: v => `${fmt(v.l)} × ${fmt(v.w)} = ${fmt(v.l*v.w)}`
    },
    parallelogram: {
      name: "Parallelogram", formula: "A = b × h",
      inputs: [{id:"b", label:"Base (b)"}, {id:"h", label:"Vertical height (h)"}],
      calculate: v => v.b * v.h,
      steps: v => `${fmt(v.b)} × ${fmt(v.h)} = ${fmt(v.b*v.h)}`
    },
    trapezium: {
      name: "Trapezium", formula: "A = ((a + b) / 2) × h",
      inputs: [{id:"a", label:"Parallel side A (a)"}, {id:"b", label:"Parallel side B (b)"}, {id:"h", label:"Height (h)"}],
      calculate: v => ((v.a + v.b) / 2) * v.h,
      steps: v => `((${fmt(v.a)} + ${fmt(v.b)}) / 2) × ${fmt(v.h)} = ${fmt(((v.a+v.b)/2)*v.h)}`
    }
  };

  let currentShape = "square";
  const fieldsEl = document.getElementById("fields");
  const formulaEl = document.getElementById("formula");
  const diagramEl = document.getElementById("diagram");
  const resultEl = document.getElementById("result");
  const stepsEl = document.getElementById("steps");
  const unitEl = document.getElementById("unit");

  function fmt(n) {
    return Number(n.toFixed(6)).toString();
  }

  function renderInputs() {
    const shape = shapes[currentShape];
    fieldsEl.innerHTML = shape.inputs.map(item => `
      <div class="field">
        <label for="input-${item.id}">${item.label}</label>
        <input id="input-${item.id}" data-key="${item.id}" type="number"
          min="0" step="any" inputmode="decimal" placeholder="Enter ${item.id}" autocomplete="off">
        <div class="hint" id="hint-${item.id}"></div>
      </div>`).join("");
    fieldsEl.querySelectorAll("input").forEach(input => input.addEventListener("input", calculate));
    formulaEl.textContent = shape.formula;
    renderDiagram();
    calculate();
  }

  // SVG illustrations use a consistent coordinate system and show the height as a dashed perpendicular.
  function renderDiagram() {
    const diagrams = {
      square: `<svg viewBox="0 0 360 230" role="img" aria-label="Square with each side labelled a">
        <rect class="shape-fill" x="105" y="35" width="150" height="150"/>
        <text class="dim-label" x="180" y="22" text-anchor="middle">a</text>
        <text class="dim-label" x="270" y="113">a</text>
        <text class="dim-label" x="180" y="208" text-anchor="middle">a</text>
        <text class="dim-label" x="83" y="113" text-anchor="end">a</text></svg>`,
      rectangle: `<svg viewBox="0 0 360 230" role="img" aria-label="Rectangle labelled length l and width w">
        <rect class="shape-fill" x="65" y="55" width="230" height="120"/>
        <text class="dim-label" x="180" y="39" text-anchor="middle">l</text>
        <text class="dim-label" x="309" y="119">w</text>
        <text class="dim-label" x="180" y="199" text-anchor="middle">l</text></svg>`,
      parallelogram: `<svg viewBox="0 0 360 230" role="img" aria-label="Parallelogram with base b and vertical height h">
        <polygon class="shape-fill" points="115,45 300,45 245,175 60,175"/>
        <line class="dim" x1="115" y1="45" x2="115" y2="175"/>
        <path d="M115 163 L127 163 L127 175" fill="none" stroke="#64748b" stroke-width="1.5"/>
        <text class="dim-label" x="180" y="199" text-anchor="middle">b</text>
        <text class="dim-label" x="97" y="112" text-anchor="end">h</text></svg>`,
      trapezium: `<svg viewBox="0 0 360 230" role="img" aria-label="Trapezium with parallel sides a and b and height h">
        <polygon class="shape-fill" points="115,48 250,48 305,175 60,175"/>
        <line class="dim" x1="115" y1="48" x2="115" y2="175"/>
        <path d="M115 163 L127 163 L127 175" fill="none" stroke="#64748b" stroke-width="1.5"/>
        <text class="dim-label" x="182" y="31" text-anchor="middle">a</text>
        <text class="dim-label" x="182" y="201" text-anchor="middle">b</text>
        <text class="dim-label" x="97" y="112" text-anchor="end">h</text></svg>`
    };
    diagramEl.innerHTML = diagrams[currentShape];
  }

  function readValues() {
    const values = {};
    let valid = true;
    shapes[currentShape].inputs.forEach(item => {
      const input = document.getElementById(`input-${item.id}`);
      const hint = document.getElementById(`hint-${item.id}`);
      const raw = input.value.trim();
      const value = Number(raw);
      const ok = raw !== "" && Number.isFinite(value) && value > 0;
      input.classList.toggle("invalid", raw !== "" && !ok);
      hint.textContent = raw !== "" && !ok ? "Enter a number greater than 0." : "";
      if (!ok) valid = false;
      values[item.id] = value;
    });
    return {values, valid};
  }

  function calculate() {
    const {values, valid} = readValues();
    const unit = unitEl.value;
    if (!valid) {
      resultEl.textContent = "—";
      document.getElementById("unit-caption").textContent = "Complete all fields with positive numbers";
      stepsEl.textContent = "Enter valid measurements to see the calculation.";
      return;
    }
    const area = shapes[currentShape].calculate(values);
    resultEl.textContent = `${fmt(area)} ${unit}`;
    document.getElementById("unit-caption").textContent = `${shapes[currentShape].name} area`;
    stepsEl.textContent = `${shapes[currentShape].steps(values)} ${unit}`;
  }

  document.querySelectorAll(".shape-btn").forEach(button => {
    button.addEventListener("click", () => {
      currentShape = button.dataset.shape;
      document.querySelectorAll(".shape-btn").forEach(b => b.classList.toggle("active", b === button));
      renderInputs();
    });
  });
  document.getElementById("calculate").addEventListener("click", calculate);
  document.getElementById("reset").addEventListener("click", () => {
    fieldsEl.querySelectorAll("input").forEach(input => input.value = "");
    fieldsEl.querySelectorAll(".hint").forEach(hint => hint.textContent = "");
    fieldsEl.querySelectorAll("input").forEach(input => input.classList.remove("invalid"));
    resultEl.textContent = "—";
    document.getElementById("unit-caption").textContent = "Enter measurements to calculate";
    stepsEl.textContent = "Your substituted formula will appear here.";
  });
  unitEl.addEventListener("change", calculate);

  renderInputs();
})();
</script>
</body>
</html>
"""

@app.get("/")
def home():
    return render_template_string(PAGE)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
