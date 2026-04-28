from datetime import datetime
from pathlib import Path
from typing import List

from .detector import DetectionResult


def generate_html_report(results: List[DetectionResult], output_path: str) -> None:
    severity_order = {"CRITICAL": 4, "HIGH": 3, "MEDIUM": 2, "LOW": 1}
    results = sorted(results, key=lambda r: severity_order.get(r.severity, 0), reverse=True)

    cards = ""
    for item in results:
        cards += f"""
        <div class="card {item.severity.lower()}">
            <div class="severity">{item.severity}</div>
            <h3>{item.category}</h3>
            <code>{item.command}</code>
            <p><strong>Reason:</strong> {item.reason}</p>
            <p><strong>Confidence:</strong> {item.confidence:.2f}</p>
            <p><strong>Anomaly Score:</strong> {item.anomaly_score:.4f}</p>
        </div>
        """

    html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>SentinelShell AI Report</title>
<style>
body {{ font-family: -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif; background:#070b14; color:#e8f0ff; margin:0; padding:32px; }}
.hero {{ border:1px solid #22304a; border-radius:24px; padding:28px; background:linear-gradient(135deg,#101a2e,#0b1020); box-shadow:0 20px 60px rgba(0,0,0,.35); }}
h1 {{ margin:0; font-size:38px; }}
.sub {{ color:#9db0d0; margin-top:8px; }}
.grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(280px,1fr)); gap:18px; margin-top:24px; }}
.card {{ border:1px solid #263854; border-radius:20px; padding:18px; background:#0c1324; }}
.card code {{ display:block; background:#050812; padding:12px; border-radius:12px; color:#dbeafe; overflow-x:auto; }}
.severity {{ font-weight:800; letter-spacing:.08em; font-size:12px; }}
.critical {{ border-color:#ef4444; }} .critical .severity {{ color:#ef4444; }}
.high {{ border-color:#f97316; }} .high .severity {{ color:#f97316; }}
.medium {{ border-color:#facc15; }} .medium .severity {{ color:#facc15; }}
.footer {{ color:#6b7d9e; margin-top:24px; font-size:13px; }}
</style>
</head>
<body>
<section class="hero">
<h1>SentinelShell AI</h1>
<div class="sub">macOS shell threat detection report · Generated {datetime.now().strftime('%Y-%m-%d %H:%M')}</div>
<p>Detected <strong>{len(results)}</strong> suspicious shell behavior event(s).</p>
</section>
<section class="grid">
{cards if cards else '<p>No suspicious commands detected.</p>'}
</section>
<div class="footer">Educational security prototype. Do not treat this as a replacement for enterprise EDR.</div>
</body>
</html>
"""

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    Path(output_path).write_text(html, encoding="utf-8")
