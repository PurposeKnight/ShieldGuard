(() => {
  const rules = [['false_urgency', /only\s+\d+\s+left|ends?\s+in|hurry|limited time|last chance/i], ['confirm_shaming', /no,?\s+i\s+(?:prefer|would rather)|paying full price/i], ['basket_sneaking', /insurance|warranty|donation|tip|protection plan/i]];
  const nodes = [...document.querySelectorAll('body *')]; let found = 0; const text = document.body?.innerText || '';
  nodes.forEach(el => { if (el.children.length > 0) return; for (const [name, re] of rules) { if (re.test(el.textContent || '')) { el.style.outline = '2px solid #e05a47'; el.dataset.shieldguard = name; el.title = `ShieldGuard: possible ${name.replace('_', ' ')}`; found++; break; } } });
  chrome.storage.local.set({lastScan: {found, url: location.href, text, title: document.title, controls: nodes.filter(n => /button|label|input/i.test(n.tagName)).map(n => n.textContent || '').slice(0, 100)}});
})();
