import React, { useState } from 'react';
import { CheckCircle, AlertTriangle, FileText, ChevronRight, Edit3 } from 'lucide-react';
import './index.css';

function App() {
  const [marks, setMarks] = useState(8);
  const [feedback, setFeedback] = useState("Good explanation of the mathematical principles, but missed a minor step in the derivation.");

  return (
    <>
      {/* Top Navbar */}
      <div style={{ height: '60px', borderBottom: '1px solid rgba(255,255,255,0.1)', display: 'flex', alignItems: 'center', padding: '0 24px', justifyContent: 'space-between' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
          <div style={{ background: 'linear-gradient(45deg, #58a6ff, #bc8cff)', WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent', fontWeight: 800, fontSize: '1.2rem' }}>
            Polaris AI Evaluator
          </div>
          <ChevronRight size={16} color="#8b949e" />
          <span className="subtext">Math 101 - Assignment 3</span>
        </div>
        <div style={{ display: 'flex', gap: '12px' }}>
          <button className="secondary-btn">Previous</button>
          <button className="primary-btn">Publish Grade</button>
        </div>
      </div>

      {/* Main Workspace */}
      <div className="three-pane-layout">
        
        {/* Pane 1: Original Document */}
        <div className="pane glass-panel">
          <h2 className="heading" style={{ display: 'flex', alignItems: 'center', gap: '8px', fontSize: '1.1rem' }}>
            <FileText size={18} /> Original Submission
          </h2>
          <div style={{ flex: 1, backgroundColor: '#000', borderRadius: '8px', display: 'flex', alignItems: 'center', justifyContent: 'center', color: '#8b949e' }}>
            {/* Placeholder for PDF Viewer */}
            <p>PDF/Image Render Area</p>
          </div>
        </div>

        {/* Pane 2: Extracted Content */}
        <div className="pane glass-panel">
          <h2 className="heading" style={{ fontSize: '1.1rem' }}>Question 4 (Math)</h2>
          <div style={{ background: 'rgba(255,255,255,0.02)', padding: '16px', borderRadius: '8px', marginBottom: '16px' }}>
            <p className="subtext" style={{ marginBottom: '8px' }}>Expected Answer:</p>
            <div style={{ fontFamily: 'monospace', fontSize: '1.1rem' }}>x = 5, y = 12</div>
          </div>
          
          <div style={{ background: 'rgba(255,255,255,0.02)', padding: '16px', borderRadius: '8px' }}>
            <p className="subtext" style={{ marginBottom: '8px' }}>Student Extracted Answer (OCR):</p>
            <div style={{ fontFamily: 'monospace', fontSize: '1.1rem', color: '#c9d1d9' }}>
              x = 5<br/>
              y = 12
            </div>
            <p className="subtext" style={{ marginTop: '16px', fontStyle: 'italic' }}>"Using the substitution method..."</p>
          </div>
        </div>

        {/* Pane 3: AI Evaluation */}
        <div className="pane glass-panel" style={{ borderLeft: '2px solid rgba(88, 166, 255, 0.3)' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '24px' }}>
            <div>
              <h2 className="heading" style={{ fontSize: '1.2rem', marginBottom: '4px' }}>AI Evaluation</h2>
              <span className="badge warning">Needs Review (Confidence: 78%)</span>
            </div>
            <div style={{ textAlign: 'right' }}>
              <div style={{ fontSize: '2rem', fontWeight: 700, color: '#58a6ff' }}>{marks}<span style={{ fontSize: '1rem', color: '#8b949e' }}>/10</span></div>
            </div>
          </div>

          <div style={{ marginBottom: '24px' }}>
            <h3 style={{ fontSize: '0.9rem', color: '#8b949e', textTransform: 'uppercase', letterSpacing: '1px', marginBottom: '12px' }}>Rubric Criteria</h3>
            
            <div style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
              <div style={{ padding: '12px', background: 'rgba(46, 160, 67, 0.1)', border: '1px solid rgba(46, 160, 67, 0.2)', borderRadius: '8px' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '4px' }}>
                  <span style={{ fontWeight: 500, display: 'flex', alignItems: 'center', gap: '6px' }}><CheckCircle size={14} color="#2ea043" /> Final Answer</span>
                  <span>5/5</span>
                </div>
                <p className="subtext" style={{ fontSize: '0.8rem' }}>SymPy validated: Expected == Student</p>
              </div>

              <div style={{ padding: '12px', background: 'rgba(210, 153, 34, 0.1)', border: '1px solid rgba(210, 153, 34, 0.2)', borderRadius: '8px' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '4px' }}>
                  <span style={{ fontWeight: 500, display: 'flex', alignItems: 'center', gap: '6px' }}><AlertTriangle size={14} color="#d29922" /> Working steps</span>
                  <span>3/5</span>
                </div>
                <p className="subtext" style={{ fontSize: '0.8rem' }}>Some working steps are ambiguous or skipped.</p>
              </div>
            </div>
          </div>

          <div style={{ flex: 1 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '8px' }}>
              <h3 style={{ fontSize: '0.9rem', color: '#8b949e', textTransform: 'uppercase', letterSpacing: '1px', margin: 0 }}>Feedback to Student</h3>
              <Edit3 size={14} color="#8b949e" style={{ cursor: 'pointer' }} />
            </div>
            <textarea 
              value={feedback}
              onChange={(e) => setFeedback(e.target.value)}
              style={{ width: '100%', height: '100px', background: 'rgba(255,255,255,0.05)', border: '1px solid rgba(255,255,255,0.1)', borderRadius: '8px', padding: '12px', color: '#fff', boxSizing: 'border-box', fontFamily: 'inherit', resize: 'vertical' }}
            />
          </div>

          <div style={{ display: 'flex', gap: '12px', marginTop: '16px' }}>
            <button className="primary-btn" style={{ flex: 1 }}>Accept & Continue</button>
            <button className="secondary-btn">Override Marks</button>
          </div>

        </div>

      </div>
    </>
  );
}

export default App;
