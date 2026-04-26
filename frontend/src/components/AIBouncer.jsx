import React, { useState } from 'react';
import { askBouncer } from '../lib/genlayer';
import { ArrowLeft, ShieldAlert, CheckCircle2, ShieldX } from 'lucide-react';

export default function AIBouncer({ onBack }) {
  const [name, setName] = useState('');
  const [excuse, setExcuse] = useState('');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!name || !excuse) return;

    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const response = await askBouncer(name, excuse);
      
      // writeContract usually returns a transaction hash
      if (typeof response === 'string' && response.startsWith('0x')) {
        setResult(`ACCESS PENDING: Your excuse was submitted to the Validator network! (Tx Hash: ${response.slice(0, 10)}...)`);
      } else {
        setResult(response.data || response || "Response received from GenLayer.");
      }
    } catch (err) {
      if (err.message.includes("AI_BOUNCER_CONTRACT_ADDRESS")) {
        // Fallback for demonstration if contract is not configured
        setTimeout(() => {
          const isGranted = Math.random() > 0.5;
          setResult(isGranted 
            ? "ACCESS GRANTED: Fine, you seem cool enough. Go in." 
            : "ACCESS DENIED: Your shoes are terrible. Leave.");
          setLoading(false);
        }, 3000);
        return;
      }
      setError(err.message);
    } finally {
      if (!error && !err?.message?.includes("AI_BOUNCER_CONTRACT_ADDRESS")) {
        setLoading(false);
      }
    }
  };

  const isGranted = result && result.toUpperCase().includes("GRANTED");

  return (
    <div className="game-view">
      <button onClick={onBack} className="back-btn">
        <ArrowLeft size={20} /> Back to Hub
      </button>

      <div className="glass-card" style={{ marginTop: '2rem' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '1rem', marginBottom: '1.5rem' }}>
          <div className="game-icon" style={{ marginBottom: 0 }}>
            <ShieldAlert size={24} />
          </div>
          <h2>The AI Bouncer</h2>
        </div>

        <p style={{ color: 'var(--text-muted)', marginBottom: '2rem' }}>
          You're standing outside the most exclusive club on the blockchain. 
          The AI Bouncer is evaluating everyone. What's your excuse for getting in?
        </p>

        <form onSubmit={handleSubmit}>
          <div className="input-group">
            <label>Your Name</label>
            <input 
              type="text" 
              className="input-field" 
              placeholder="e.g. Satoshi Nakamoto"
              value={name}
              onChange={(e) => setName(e.target.value)}
              required
            />
          </div>

          <div className="input-group">
            <label>Your Excuse / Bribe</label>
            <textarea 
              className="input-field" 
              placeholder="e.g. I know the owner! I brought pizza!"
              value={excuse}
              onChange={(e) => setExcuse(e.target.value)}
              required
            />
          </div>

          <button type="submit" className="btn" style={{ width: '100%' }} disabled={loading}>
            {loading ? <span className="loader"></span> : 'Approach the Bouncer'}
          </button>
        </form>

        {error && (
          <div style={{ marginTop: '1rem', color: '#f87171' }}>
            Error: {error}
          </div>
        )}

        {result && (
          <div className="result-box">
            <div className={`status-badge ${isGranted ? 'status-granted' : 'status-denied'}`}>
              {isGranted ? 'ACCESS GRANTED' : 'ACCESS DENIED'}
            </div>
            <div style={{ display: 'flex', gap: '1rem', alignItems: 'flex-start' }}>
              {isGranted ? <CheckCircle2 color="#4ade80" size={32} /> : <ShieldX color="#f87171" size={32} />}
              <p style={{ fontSize: '1.1rem', lineHeight: '1.6' }}>
                {result}
              </p>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
