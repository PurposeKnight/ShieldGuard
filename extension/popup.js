chrome.storage.local.get('lastScan', ({lastScan}) => { document.getElementById('summary').textContent = lastScan ? `${lastScan.found} potential dark pattern(s) found.` : 'No scan data yet.'; });
