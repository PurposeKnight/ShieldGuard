chrome.storage.local.get('lastScan', async ({lastScan}) => {
  const summary = document.getElementById('summary'); const findings = document.getElementById('findings');
  if (!lastScan) { summary.textContent = 'No scan data yet.'; return; }
  summary.textContent = `${lastScan.found} potential dark pattern(s) found.`;
  try {
    const response = await fetch('http://localhost:8000/api/analyze/dark-patterns', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(lastScan)});
    const report = await response.json();
    report.findings.forEach(item => { const li = document.createElement('li'); li.textContent = `${item.tactic.replace('_', ' ')}: ${item.explanation}`; findings.appendChild(li); });
  } catch (_) {
    const li = document.createElement('li'); li.textContent = 'Offline mode: local heuristic highlights are active.'; findings.appendChild(li);
  }
});
