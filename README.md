<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <title>Flood Analysis Report — Punjab, Uttarakhand & Delhi</title>
  <meta name="description" content="Comprehensive flood impact analysis for Punjab, Uttarakhand & Delhi. Data-driven insights, visuals, and preparedness recommendations." />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap" rel="stylesheet">
  <style>
    :root{
      --bg: #0f172a;
      --card: #0b1220;
      --muted: #9aa4bf;
      --accent: #0ea5a4;
      --accent-2: #06b6d4;
      --glass: rgba(255,255,255,0.03);
      --maxw: 1000px;
    }
    *{box-sizing:border-box}
    html,body{height:100%;margin:0;background:linear-gradient(180deg,#071029 0%,#081226 60%);font-family:Inter,system-ui,Segoe UI,Roboto,'Helvetica Neue',Arial;color:#e6eef8}
    .container{max-width:var(--maxw);margin:36px auto;padding:28px}
    .header{display:flex;gap:20px;align-items:center}
    .logo{width:84px;height:84px;border-radius:12px;background:linear-gradient(135deg,var(--accent),var(--accent-2));display:flex;align-items:center;justify-content:center;font-weight:700;color:#042024;font-size:28px}
    h1{margin:0;font-size:28px}
    p.lead{margin:6px 0 0;color:var(--muted)}

    .grid{display:grid;grid-template-columns:1fr 320px;gap:20px;margin-top:22px}
    .card{background:linear-gradient(180deg,rgba(255,255,255,0.02),transparent);border:1px solid rgba(255,255,255,0.03);padding:18px;border-radius:12px}

    .section-title{display:flex;align-items:center;gap:10px;margin-bottom:12px}
    .badge{background:var(--glass);padding:6px 10px;border-radius:8px;font-weight:600;color:var(--muted);font-size:13px}
    .meta{font-size:13px;color:var(--muted)}

    .highlights{display:flex;flex-direction:column;gap:12px}
    .hl-item{display:flex;gap:12px;align-items:flex-start}
    .hl-icon{width:44px;height:44;border-radius:10px;display:flex;align-items:center;justify-content:center;background:rgba(255,255,255,0.02);font-size:18px}
    .hl-text h4{margin:0 0 6px;font-size:16px}
    .hl-text p{margin:0;color:var(--muted);font-size:14px}

    table{width:100%;border-collapse:collapse;margin-top:8px}
    th,td{padding:10px;text-align:left;border-bottom:1px solid rgba(255,255,255,0.03);font-size:14px}
    th{color:var(--muted);font-weight:600}

    .cta{display:flex;gap:12px;align-items:center;margin-top:14px}
    .btn{background:linear-gradient(90deg,var(--accent),var(--accent-2));padding:10px 14px;border-radius:10px;color:#002023;font-weight:700;border:none;cursor:pointer}
    .btn.ghost{background:transparent;border:1px solid rgba(255,255,255,0.06);color:var(--muted);font-weight:600}

    .footer{margin-top:18px;color:var(--muted);font-size:13px}

    /* responsive */
    @media (max-width:900px){
      .grid{grid-template-columns:1fr;}
      .logo{width:64px;height:64px;font-size:20px}
    }

    /* small info boxes */
    .info-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:12px}
    .info{background:rgba(255,255,255,0.02);padding:12px;border-radius:10px}
    .quote{font-style:italic;color:var(--muted);margin:10px 0}

  </style>
</head>
<body>
  <div class="container">
    <header class="header">
      <div class="logo">FA</div>
      <div>
        <h1>Flood Analysis Report — <span style="font-weight:600">Punjab, Uttarakhand &amp; Delhi</span></h1>
        <p class="lead">Comprehensive assessment of flood impact, preparedness recommendations, and data-driven relief allocation.</p>
      </div>
    </header>

    <main class="grid">
      <section>
        <div class="card">
          <div class="section-title">
            <div class="badge">Overview</div>
            <div class="meta">Made by: <strong>Shruti Somvanshi</strong> • Data: news channels &amp; official reports</div>
          </div>
          <p>This project analyzes property loss, lives lost, agricultural damage and government relief needs across three states. Visualizations and a preparedness framework are included to help decision-makers prioritise resources.</p>

          <hr style="border:none;border-top:1px solid rgba(255,255,255,0.03);margin:16px 0">

          <div class="highlights">
            <div class="hl-item">
              <div class="hl-icon">🌾</div>
              <div class="hl-text">
                <h4>Punjab — Property Losses</h4>
                <p>Highest damage due to flat geography and extensive agriculture. Urgent need to strengthen embankments and modernize drainage.</p>
              </div>
            </div>

            <div class="hl-item">
              <div class="hl-icon">🏔️</div>
              <div class="hl-text">
                <h4>Uttarakhand — Lives Lost</h4>
                <p>Hilly terrain causes landslides and flash floods — fatalities are higher. Emphasis on evacuation planning and slope stabilization.</p>
              </div>
            </div>

            <div class="hl-item">
              <div class="hl-icon">🌆</div>
              <div class="hl-text">
                <h4>Delhi — Urban Flooding</h4>
                <p>Lower fatalities but significant urban disruption. Improved drainage and timely warnings reduce impact.</p>
              </div>
            </div>
          </div>

          <hr style="border:none;border-top:1px solid rgba(255,255,255,0.03);margin:16px 0">

          <h3 style="margin:0 0 8px">Relief Budget Analysis</h3>
          <p class="meta">Evidence-based fund allocation recommendations to address state-wise needs.</p>

          <table>
            <thead>
              <tr><th>Rank</th><th>State</th><th>Impact</th><th>Recommendation</th></tr>
            </thead>
            <tbody>
              <tr><td>1</td><td>Punjab</td><td>Highest property &amp; crop loss</td><td>Large relief fund + agricultural compensation</td></tr>
              <tr><td>2</td><td>Himachal Pradesh</td><td>Moderate — landslides</td><td>Infrastructure repair & landslide mitigation</td></tr>
              <tr><td>3</td><td>Delhi</td><td>Low — urban flooding</td><td>Drainage upgrades & local early warnings</td></tr>
            </tbody>
          </table>

          <div style="margin-top:14px" class="info-grid">
            <div class="info">
              <strong>Data Sources</strong>
              <p class="meta">News channels, government reports, field updates.</p>
            </div>
            <div class="info">
              <strong>Tools</strong>
              <p class="meta">Python, Pandas, Matplotlib, Seaborn, Gamma App.</p>
            </div>
          </div>

        </div>

        <div class="card" style="margin-top:16px">
          <div class="section-title">
            <div class="badge">Preparedness Framework</div>
            <div class="meta">Practical steps for immediate and long-term resilience</div>
          </div>

          <ul style="margin:0 0 8px 20px;color:var(--muted)">
            <li><strong>Early Warning Systems:</strong> Real-time alerts, automated sirens, community drills.</li>
            <li><strong>Health & Sanitation:</strong> Clean water, waste management, vaccination & medical readiness at relief camps.</li>
            <li><strong>Infrastructure:</strong> Embankment strengthening, drainage modernization, floodplain zoning.</li>
            <li><strong>Community Engagement:</strong> Local volunteer training, awareness programs and emergency communication lines.</li>
          </ul>

          <p class="quote">“The strength of Punjab lies not only in its land, but in the unity of its people.”</p>
        </div>

      </section>

      <aside>
        <div class="card">
          <div class="section-title">
            <div class="badge">Snapshot</div>
            <div class="meta">Quick facts &amp; call to action</div>
          </div>

          <p><strong>Top Concern:</strong> Punjab — highest property loss and highest relief budget requirement.</p>
          <p><strong>Most Fatalities:</strong> Himachal Pradesh &amp; Uttarakhand (landslides &amp; flash floods).</p>

          <div style="margin-top:12px">
            <button class="btn">View Full Report (PDF)</button>
            <button class="btn ghost">Download Data</button>
          </div>

          <div style="margin-top:12px;">
            <h4 style="margin:0 0 8px">Contact</h4>
            <p class="meta">Shruti Somvanshi — Data Analyst &amp; Researcher</p>
            <p class="meta">GitHub: <a href="#" style="color:var(--accent-2)">github.com/shruti</a></p>
          </div>

          <hr style="border:none;border-top:1px solid rgba(255,255,255,0.03);margin:14px 0">

          <div>
            <h4 style="margin:0 0 6px">Key Recommendations</h4>
            <ol style="margin:0 0 8px 20px;color:var(--muted)">
              <li>Prioritise embankment repairs in Punjab</li>
              <li>Implement slope stabilization in Uttarakhand</li>
              <li>Upgrade urban drains in Delhi</li>
              <li>Deploy targeted relief funds based on data</li>
            </ol>
          </div>
        </div>

        <div class="card" style="margin-top:16px">
          <h4 style="margin:0 0 8px">Visuals &amp; Code</h4>
          <p class="meta">Charts and code used for analysis are included in the project folder. Use the Python scripts to reproduce plots and tables.</p>
          <p class="meta">Preview graphs were generated using Gamma App.</p>
        </div>

        <div class="footer" style="margin-top:14px">Last updated: Nov 2025 • License: CC BY-NC-SA</div>
      </aside>

    </main>

  </div>
</body>
</html>
