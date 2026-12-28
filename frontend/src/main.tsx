import React, { useState } from 'react';
import { createRoot } from 'react-dom/client';
import { ShieldCheck, Link2, Smartphone, MessageSquareWarning, ReceiptText } from 'lucide-react';
import './styles.css';

const API = 'http://localhost:8000/api';
const demos = [
  { label: 'Electricity KYC SMS', kind: 'message', value: 'TRAI warning: your electricity account will be blocked in 2 hours. Verify KYC and install AnyDesk.' },
  { label: 'Disguised UPI link', kind: 'url', value: 'http://bit.ly/urgent-kyc-refund' },
  { label: 'Malicious APK manifest', kind: 'apk', value: '<uses-permission android:name="android.permission.READ_SMS"/><uses-permission android:name="android.permission.BIND_ACCESSIBILITY_SERVICE"/><uses-permission android:name="android.permission.SYSTEM_ALERT_WINDOW"/>' },
  { label: 'Auto-renewing trial receipt', kind: 'receipt', value: 'Thanks to StreamBox. 7 day trial. Auto-renews at ₹499.' },
];
function App() {
  const [tab, setTab] = useState<'sandbox'|'guard'>('sandbox');
  const [input, setInput] = useState(demos[0].value); const [kind, setKind] = useState('message'); const [result, setResult] = useState<any>(null);
  async function analyze() { const endpoint = kind === 'url' ? 'url' : kind === 'message' ? 'message' : kind === 'upi' ? 'upi' : kind === 'receipt' ? 'receipt' : 'apk'; const res = await fetch(`${API}/analyze/${endpoint}`, { method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({text: input}) }); setResult(await res.json()); }
  return <main><header><div className="brand"><ShieldCheck size={30}/><div><b>ShieldGuard</b><small>Consumer protection suite</small></div></div><span className="status">● Local analysis ready</span></header>
    <section className="hero"><p className="eyebrow">THREAT ANALYSIS CENTER</p><h1>Make a safer decision<br/><em>before you click or pay.</em></h1><p>Analyze suspicious messages, payment intents, links, and app permissions in a private sandbox.</p></section>
    <nav><button className={tab==='sandbox'?'active':''} onClick={()=>setTab('sandbox')}><MessageSquareWarning/> Scam Sandbox</button><button className={tab==='guard'?'active':''} onClick={()=>setTab('guard')}><ReceiptText/> Subscription & Dark-Pattern Guard</button></nav>
    {tab==='sandbox' ? <section className="panel"><div className="panel-head"><div><h2>Suspicious content sandbox</h2><p>Paste evidence for a static, safe breakdown. Nothing is executed or rendered.</p></div><select value={kind} onChange={e=>setKind(e.target.value)}><option value="message">SMS / WhatsApp</option><option value="url">URL</option><option value="upi">UPI intent</option><option value="apk">APK manifest text</option></select></div><textarea value={input} onChange={e=>setInput(e.target.value)} /><div className="demo-row">{demos.map(d=><button onClick={()=>{setInput(d.value);setKind(d.kind)}}>{d.label}</button>)}</div><button className="primary" onClick={analyze}>Analyze safely →</button>{result&&<div className={`result ${result.verdict.toLowerCase().replace(' ','-')}`}><strong>{result.verdict}</strong><span className="score">{result.score}/100 risk</span><ul>{result.reasons?.map((r:string)=><li>{r}</li>)}</ul><button className="copy" onClick={()=>navigator.clipboard?.writeText('I want to report suspected cyber fraud. Evidence: '+input)}>Copy report template for 1930</button></div>}</section> : <section className="panel guard"><div className="guard-card"><Link2/><h2>Live checkout protection</h2><p>Load the ShieldGuard extension to highlight false urgency, basket sneaking, confirm shaming, and drip pricing while you shop.</p><a href="../mock-store/index.html">Open Dark Pattern Test Store →</a></div><div className="guard-card"><ReceiptText/><h2>Trial & receipt tracker</h2><p>Paste a confirmation email to extract merchant, trial duration, renewal amount, and a 48-hour warning.</p><textarea placeholder="Thanks to StreamBox..." value={input} onChange={e=>setInput(e.target.value)}/><button className="primary" onClick={analyze}>Parse receipt →</button></div></section>}
  </main>
}
createRoot(document.getElementById('root')!).render(<App/>);
