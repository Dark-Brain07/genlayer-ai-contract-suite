import React, { useState } from 'react';
import { Gamepad2, ShieldAlert, Sparkles, Plus } from 'lucide-react';
import AIBouncer from './components/AIBouncer';

function App() {
  const [activeGame, setActiveGame] = useState(null);

  // List of available games
  const games = [
    {
      id: 'ai-bouncer',
      title: 'The AI Bouncer',
      description: 'Try to convince an uncompromising AI Bouncer to let you into an exclusive club. Your excuse better be good!',
      icon: <ShieldAlert size={24} />,
      component: <AIBouncer onBack={() => setActiveGame(null)} />
    },
    // New games will be added here daily!
  ];

  if (activeGame) {
    const game = games.find(g => g.id === activeGame);
    return (
      <div className="app-container">
        <div className="bg-glow"></div>
        {game.component}
      </div>
    );
  }

  return (
    <div className="app-container">
      <div className="bg-glow"></div>
      
      <header className="header">
        <h1>GenLayer Arcade</h1>
        <p>A collection of Intelligent Contract games powered by GenVM.</p>
      </header>

      <div className="game-grid">
        {games.map(game => (
          <div 
            key={game.id} 
            className="glass-card game-card"
            onClick={() => setActiveGame(game.id)}
          >
            <div className="game-icon">
              {game.icon}
            </div>
            <h3 className="game-title">{game.title}</h3>
            <p className="game-desc">{game.description}</p>
            <button className="btn btn-secondary">Play Now</button>
          </div>
        ))}

        {/* Coming Soon Placeholder */}
        <div className="glass-card game-card" style={{ borderStyle: 'dashed', opacity: 0.7 }}>
          <div className="game-icon" style={{ background: 'rgba(255,255,255,0.1)' }}>
            <Plus size={24} />
          </div>
          <h3 className="game-title">More Coming Soon</h3>
          <p className="game-desc">A new AI-powered intelligent game drops here every single day. Check back tomorrow!</p>
          <button className="btn btn-secondary" disabled>Locked</button>
        </div>
      </div>
    </div>
  );
}

export default App;
