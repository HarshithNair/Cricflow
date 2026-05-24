import React, { useState, useEffect } from 'react';

// Source of Truth Data Scenarios
const SCENARIOS = {
  caught_behind: {
    id: "caught_behind",
    label: "Caught Behind",
    matchState: { over: "14.3", bowler: "Jasprit Bumrah", batsman: "Virat Kohli" },
    frameIndex: 142,
    audio: "🔊 Boom! A clear frequency spike clocked at 2.4 kHz. That's definitely leather hitting willow wood!",
    visual: "🔍 Frame 142 shows the ball's outer edge perfectly clipping the bat profile.",
    temporal: "⏱️ Super-precise! The sound wave and visual contact align within 0.8 milliseconds.",
    verdict: "OUT",
    verdictType: "Caught Behind",
    message: "Got him! CricFlow caught a distinct edge. The batter is walking!"
  },
  lbw: {
    id: "lbw",
    label: "LBW Shout",
    matchState: { over: "44.1", bowler: "R. Ashwin", batsman: "Steve Smith" },
    frameIndex: 289,
    audio: "🔇 A dull, low thud heard at 320 Hz. The ball made contact with a soft pad surface here.",
    visual: "📈 Trajectory vectors calculated! The ball pitched in line, struck in line, and was 98.4% projected to crash straight into the middle stump.",
    temporal: "⏱️ Synced up! Pad contact and visual impact match within a perfect 1.2ms window.",
    verdict: "OUT",
    verdictType: "LBW",
    message: "Plumb! The trajectory projection shows this ball crashing directly into the bails. Out!"
  },
  clean_beat: {
    id: "clean_beat",
    label: "Clean Beat",
    matchState: { over: "2.5", bowler: "Mitchell Starc", batsman: "Rohit Sharma" },
    frameIndex: 67,
    audio: "🍃 Absolute silence on the microphones. Only standard stadium crowd ambience detected.",
    visual: "📏 Safe and sound! Tracking pixels confirm a wide 14-pixel clearance gap between the ball and the bat edge.",
    temporal: "✖️ Zero overlap between visual coordinates and acoustic anomalies.",
    verdict: "NOT OUT",
    verdictType: "Clean Beat",
    message: "Fantastic review! The ball beat the bat cleanly with a massive gap. Not Out!"
  }
};

export default function CricFlowDashboard() {
  const [activeScenario, setActiveScenario] = useState(null);
  const [loadingStep, setLoadingStep] = useState(0);
  const [analysisComplete, setAnalysisComplete] = useState(false);
  const [showModal, setShowModal] = useState(false);
  const [toastMessage, setToastMessage] = useState("");
  const [uploadFileName, setUploadFileName] = useState("");
  const [isUploading, setIsUploading] = useState(false);

  // Setup the automated loading sequence steps
  const loadingStepsText = [
    "👀 Scanning the scoreboard... got it!",
    "🎧 Listening to the stump microphones...",
    "📐 Calculating the ball's flight path...",
    "✅ Analysis locked. Rendering verdict..."
  ];

  // Handle Scenario Clicks
  const triggerScenario = (scenarioId) => {
    setActiveScenario(scenarioId);
    setLoadingStep(0);
    setAnalysisComplete(false);
  };

  // Automated loading sequence logic
  useEffect(() => {
    if (activeScenario && loadingStep < 4) {
      const delays = [0, 600, 1200, 1800];
      const timer = setTimeout(() => {
        setLoadingStep(prev => prev + 1);
      }, 600); // Progress every 600ms

      return () => clearTimeout(timer);
    } else if (activeScenario && loadingStep === 4) {
      const finalTimer = setTimeout(() => {
        setAnalysisComplete(true);
      }, 300);
      return () => clearTimeout(finalTimer);
    }
  }, [activeScenario, loadingStep]);

  // Handle mock file uploads
  const handleFileChange = (e) => {
    if (e.target.files && e.target.files.length > 0) {
      const file = e.target.files[0];
      setUploadFileName(file.name);
      setIsUploading(true);
      
      // Simulate analysis of uploaded clip
      setTimeout(() => {
        setIsUploading(false);
        // Automatically trigger a random scenario for demonstration
        const scenarios = ['caught_behind', 'lbw', 'clean_beat'];
        const randomScenario = scenarios[Math.floor(Math.random() * scenarios.length)];
        triggerScenario(randomScenario);
        showToast(`✅ Successfully uploaded "${file.name}"! Initializing AI Officiating pipeline...`);
      }, 1000);
    }
  };

  // Toast helper
  const showToast = (msg) => {
    setToastMessage(msg);
    setTimeout(() => {
      setToastMessage("");
    }, 4000);
  };

  // Active scenario details shortcut
  const scenarioData = activeScenario ? SCENARIOS[activeScenario] : null;

  return (
    <div className="h-screen w-screen flex flex-col overflow-hidden bg-[#EBF5EE] text-[#0F263E] font-dmsans select-none relative p-4 gap-4">
      {/* Inject Fonts & Custom CSS Utilities */}
      <style dangerouslySetInnerHTML={{__html: `
        @import url('https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@0,300;0,400;0,700;0,900;1,700&family=DM+Sans:ital,opsz,wght@0,9..40,100..1000;1,9..40,100..1000&display=swap');
        
        .font-barlow {
          font-family: 'Barlow Condensed', sans-serif;
        }
        .font-dmsans {
          font-family: 'DM Sans', sans-serif;
        }
        
        /* Custom scrollbars for clean UI */
        .custom-scrollbar::-webkit-scrollbar {
          width: 6px;
        }
        .custom-scrollbar::-webkit-scrollbar-track {
          background: transparent;
        }
        .custom-scrollbar::-webkit-scrollbar-thumb {
          background: #CBD5E1;
          border-radius: 4px;
        }
        .custom-scrollbar::-webkit-scrollbar-thumb:hover {
          background: #94A3B8;
        }
        
        /* Button Scale hover effects */
        .hover-lift {
          transition: transform 0.2s cubic-bezier(0.175, 0.885, 0.32, 1.275), background-color 0.2s ease, border-color 0.2s ease;
        }
        .hover-lift:hover {
          transform: scale(1.05);
        }
        .hover-lift:active {
          transform: scale(0.98);
        }
        
        /* Pulse border animation */
        @keyframes border-pulse {
          0%, 100% { border-color: rgba(0, 230, 118, 0.4); box-shadow: 0 0 0 0px rgba(0, 230, 118, 0.2); }
          50% { border-color: rgba(0, 230, 118, 1); box-shadow: 0 0 8px 2px rgba(0, 230, 118, 0.3); }
        }
        .animate-border-pulse {
          animation: border-pulse 2s infinite ease-in-out;
        }

        /* SVG Glow Pulse */
        @keyframes peak-pulse {
          0%, 100% { transform: scale(1); opacity: 1; }
          50% { transform: scale(1.3); opacity: 0.6; }
        }
        .pulse-peak {
          transform-origin: center;
          animation: peak-pulse 1.2s infinite ease-in-out;
        }
      `}} />

      {/* Header Bar */}
      <header className="flex justify-between items-center bg-white border border-[#CBD5E1]/60 px-5 py-3 rounded-2xl shadow-sm z-10">
        <div className="flex items-center gap-3">
          <img src="/public/logo.jpg" alt="CricFlow Logo" className="w-12 h-12 rounded-xl object-cover border border-gray-100 shadow-sm" />

          <div>
            <h1 className="text-xl font-bold font-barlow tracking-wider leading-none">CRICFLOW</h1>
            <p className="text-xs text-[#6B7A90] font-semibold">The Intelligent AI Cricket Officiating Center</p>
          </div>
        </div>

        <div className="flex items-center gap-4">
          <span className="text-xs font-bold text-[#6B7A90] flex items-center gap-1.5">
            <span className="h-2 w-2 rounded-full bg-[#00E676] inline-block animate-ping"></span>
            LIVE RADAR FEED
          </span>
          <button 
            onClick={() => setShowModal(true)}
            className="hover-lift bg-[#FFD600] text-[#0F263E] px-4 py-1.5 rounded-lg text-xs font-bold shadow-sm"
          >
            🌟 UPGRADE TO PRO
          </button>
        </div>
      </header>

      {/* MAIN 3-ZONE COCKPIT LAYOUT */}
      <main className="flex-1 flex flex-row gap-4 min-h-0 overflow-hidden pb-2">
        
        {/* ZONE 1: CONTROLLER DECK (Left, 25%) */}
        <section className="w-1/4 flex flex-col gap-4 overflow-y-auto custom-scrollbar pr-1">
          
          {/* 1A. Upload Dropzone */}
          <div className="bg-white rounded-2xl border border-[#CBD5E1]/60 p-5 shadow-sm flex flex-col items-center justify-center text-center relative group min-h-[160px]">
            <input 
              type="file" 
              accept="video/*" 
              className="absolute inset-0 w-full h-full opacity-0 cursor-pointer z-20"
              onChange={handleFileChange}
            />
            <div className="w-16 h-16 rounded-full bg-[#E2EFE5] flex items-center justify-center text-3xl mb-3 border border-[#CBD5E1]/40 group-hover:border-[#0F263E] transition-colors duration-200">
              🏏
            </div>
            <p className="text-xs font-bold text-[#0F263E] mb-1">
              {isUploading ? "Uploading match footage..." : uploadFileName ? `Uploaded: ${uploadFileName}` : "Drop your match clip here"}
            </p>
            <p className="text-[10px] text-[#6B7A90]">
              {isUploading ? "Initializing vision processors..." : "or click to upload raw mp4/mov clips"}
            </p>
            
            {/* Hover visual borders */}
            <div className="absolute inset-2 border border-dashed border-[#CBD5E1] rounded-xl pointer-events-none group-hover:border-[#0F263E] transition-colors duration-200 z-10"></div>
          </div>

          {/* 1B. Stadium Membership Pass */}
          <div className="rounded-2xl bg-gradient-to-br from-[#0F263E] to-[#1A3A5C] text-white p-5 shadow-md flex flex-col justify-between relative overflow-hidden">
            {/* Physical card lines */}
            <div className="absolute top-0 right-0 w-32 h-32 bg-white/5 rounded-full -mr-10 -mt-10 pointer-events-none"></div>
            
            <div>
              <div className="flex justify-between items-start mb-3">
                <span className="text-[10px] font-bold tracking-wider text-white/60 font-barlow">🏟️ MY STADIUM PASS</span>
                <span className="px-2 py-0.5 rounded bg-white/10 text-[9px] font-bold text-white/90">FREE TIER</span>
              </div>
              <h3 className="text-sm font-bold tracking-wide">RAKESH NAIR</h3>
              
              {/* Custom detailed visual bar for scan limits */}
              <div className="mt-4">
                <div className="flex gap-1.5 mb-1.5">
                  <div className="h-1.5 w-full bg-[#00E676] rounded-sm"></div>
                  <div className="h-1.5 w-full bg-[#00E676] rounded-sm"></div>
                  <div className="h-1.5 w-full bg-[#00E676] rounded-sm"></div>
                  <div className="h-1.5 w-full bg-white/20 rounded-sm"></div>
                  <div className="h-1.5 w-full bg-white/20 rounded-sm"></div>
                </div>
                <div className="flex justify-between text-[9px] font-semibold text-white/70">
                  <span>3 of 5 daily scans remaining</span>
                  <span>60% Daily Limit</span>
                </div>
              </div>
            </div>

            <button 
              onClick={() => setShowModal(true)}
              className="mt-5 text-left text-xs font-bold text-[#FFD600] hover:text-[#00E676] hover-lift inline-block cursor-pointer"
            >
              ⚡ Unlock Unlimited for ₹499/mo ($5.99) →
            </button>
          </div>

          {/* 1C. Scenario Selector */}
          <div className="flex flex-col gap-2">
            <h4 className="text-xs font-bold text-[#6B7A90] tracking-wider uppercase pl-1">Target Scenarios</h4>
            {Object.values(SCENARIOS).map((scenario) => {
              const isActive = activeScenario === scenario.id;
              let icon = "🎯";
              if (scenario.id === "lbw") icon = "🦵";
              if (scenario.id === "clean_beat") icon = "☀️";

              return (
                <button
                  key={scenario.id}
                  onClick={() => triggerScenario(scenario.id)}
                  className={`hover-lift text-left w-full px-4 py-3.5 rounded-xl border font-bold text-xs flex justify-between items-center transition-all ${
                    isActive 
                      ? 'bg-[#0F263E] border-[#0F263E] text-white shadow-md' 
                      : 'bg-white border-[#CBD5E1]/60 text-[#0F263E] hover:bg-[#0F263E]/5'
                  }`}
                >
                  <span className="flex items-center gap-2">
                    <span className="text-sm">{icon}</span>
                    <span>Scenario: {scenario.label}</span>
                  </span>
                  <span className={`text-[9px] px-2 py-0.5 rounded font-bold ${
                    isActive ? 'bg-white/20 text-white' : 'bg-[#E2EFE5] text-[#6B7A90]'
                  }`}>
                    {scenario.id === 'clean_beat' ? 'NOT OUT' : 'OUT'}
                  </span>
                </button>
              );
            })}
          </div>

          {/* 1D. Animated Progress Bar Sequence */}
          {activeScenario && (
            <div className="bg-white rounded-2xl border border-[#CBD5E1]/60 p-4 shadow-sm flex flex-col gap-3">
              <div className="flex justify-between items-center">
                <h4 className="text-xs font-bold text-[#0F263E] tracking-wide">AI Officiating Log</h4>
                <span className="text-[10px] bg-[#E2EFE5] text-[#0F263E] px-2 py-0.5 rounded font-bold">
                  {analysisComplete ? "LOCKED" : `${loadingStep * 25}%`}
                </span>
              </div>
              
              {/* Tiny overall loading bar */}
              <div className="w-full bg-[#E2EFE5] h-1.5 rounded-full overflow-hidden">
                <div 
                  className="bg-[#0F263E] h-full transition-all duration-500 ease-out"
                  style={{ width: `${loadingStep * 25}%` }}
                ></div>
              </div>

              {/* Step checklist */}
              <div className="flex flex-col gap-2.5 mt-1 relative pl-5 border-l-2 border-[#D2E7D7]">
                {loadingStepsText.map((stepText, index) => {
                  const isDone = loadingStep > index;
                  const isCurrent = loadingStep === index;
                  
                  return (
                    <div key={index} className="relative text-xs">
                      {/* Connection bullet icon */}
                      <span className={`absolute -left-[27px] top-0.5 w-3.5 h-3.5 rounded-full flex items-center justify-center text-[8px] font-bold border transition-colors ${
                        isDone 
                          ? 'bg-[#00E676] border-[#00E676] text-[#0F263E]' 
                          : isCurrent 
                            ? 'bg-[#FFD600] border-[#0F263E] text-[#0F263E] animate-pulse'
                            : 'bg-white border-[#CBD5E1] text-transparent'
                      }`}>
                        {isDone ? "✓" : ""}
                      </span>
                      
                      <p className={`font-semibold transition-opacity duration-300 ${
                        isDone || isCurrent ? 'opacity-100 text-[#0F263E]' : 'opacity-30 text-[#6B7A90]'
                      }`}>
                        {stepText}
                      </p>
                    </div>
                  );
                })}
              </div>
            </div>
          )}

        </section>

        {/* WELCOME STATE / EVIDENCE & VERDICT COLUMNS */}
        {!analysisComplete ? (
          /* Empty Dashboard Placeholder - Welcome Stadium Pass Grid */
          <section className="flex-1 bg-white border border-[#CBD5E1]/60 rounded-3xl p-8 flex flex-col justify-center items-center text-center relative overflow-hidden">
            {/* Background design accents mimicking a stadium field */}
            <div className="absolute inset-0 border-[6px] border-[#E2EFE5] rounded-[22px] pointer-events-none opacity-50"></div>
            <div className="absolute w-[350px] h-[350px] rounded-full border border-[#E2EFE5] -bottom-40 pointer-events-none"></div>
            <div className="absolute w-[200px] h-[200px] rounded-full border-2 border-dashed border-[#E2EFE5] -bottom-10 pointer-events-none"></div>
            
            <div className="max-w-md flex flex-col items-center">
              <span className="text-5xl mb-4 animate-bounce">🏟️</span>
              <h2 className="text-2xl font-bold font-barlow tracking-wider text-[#0F263E]">OFFICIATING CO-COCKPIT</h2>
              <p className="text-sm text-[#6B7A90] font-semibold mt-2 mb-6">
                CricFlow is warming up. Choose one of the scenario preset triggers in the controller deck or drop a custom video clip to start scanning vectors.
              </p>
              
              {/* Visual mini-indicator pointing to the left */}
              <div className="flex items-center gap-2 text-xs font-bold text-[#0F263E] bg-[#E2EFE5] px-4 py-2 rounded-xl border border-[#CBD5E1]/40">
                <span className="animate-ping h-2 w-2 rounded-full bg-[#FFD600]"></span>
                <span>Awaiting target selection on the left...</span>
              </div>
            </div>
          </section>
        ) : (
          <>
            {/* ZONE 2: PLAIN-ENGLISH EVIDENCE BOARD (Center, 45%) */}
            <section className="w-[45%] flex flex-col gap-4 overflow-y-auto custom-scrollbar pr-1">
              
              {/* Panel 1 — Match Snapshot (OCR Data) */}
              <div className="bg-white rounded-2xl border border-[#CBD5E1]/60 p-4 shadow-sm">
                <h4 className="text-xs font-bold text-[#6B7A90] tracking-wider uppercase mb-3 pl-0.5">Match Snapshot (OCR Data Lock)</h4>
                
                <div className="grid grid-cols-2 gap-3">
                  {/* Bowler Card */}
                  <div className="bg-[#E2EFE5]/50 rounded-xl p-3 border border-[#CBD5E1]/30 flex items-center gap-3">
                    <span className="text-2xl">🎳</span>
                    <div>
                      <span className="text-[9px] uppercase font-bold tracking-wider text-[#6B7A90]">Bowler</span>
                      <h5 className="text-xs font-bold text-[#0F263E] leading-none">{scenarioData.matchState.bowler}</h5>
                      <span className="text-[10px] text-[#6B7A90] font-semibold">Over {scenarioData.matchState.over}</span>
                    </div>
                  </div>

                  {/* Batsman Card */}
                  <div className="bg-[#E2EFE5]/50 rounded-xl p-3 border border-[#CBD5E1]/30 flex items-center gap-3">
                    <span className="text-2xl">🏏</span>
                    <div>
                      <span className="text-[9px] uppercase font-bold tracking-wider text-[#6B7A90]">Batsman</span>
                      <h5 className="text-xs font-bold text-[#0F263E] leading-none">{scenarioData.matchState.batsman}</h5>
                      <span className="text-[10px] text-[#00E676] font-bold">On Strike</span>
                    </div>
                  </div>
                </div>
              </div>

              {/* Panel 2 — Acoustic Detector */}
              <div className="bg-white rounded-2xl border border-[#CBD5E1]/60 p-4 shadow-sm flex flex-col gap-3">
                <div className="flex justify-between items-center">
                  <h4 className="text-xs font-bold text-[#6B7A90] tracking-wider uppercase pl-0.5">🎧 Stump Microphone Analysis</h4>
                  <span className="text-[9px] px-2 py-0.5 rounded font-bold bg-[#E2EFE5] text-[#0F263E]">192 kHz Audio Feed</span>
                </div>

                {/* SVG wave representation */}
                {activeScenario === 'caught_behind' || activeScenario === 'lbw' ? (
                  <div className="relative">
                    <svg viewBox="0 0 400 120" className="w-full h-28 bg-[#0F263E]/5 rounded-xl border border-[#0F263E]/10 p-2">
                      <line x1="0" y1="60" x2="400" y2="60" stroke="#0F263E" strokeOpacity="0.1" strokeDasharray="4 4" />
                      <line x1="200" y1="0" x2="200" y2="120" stroke="#0F263E" strokeOpacity="0.1" strokeDasharray="4 4" />
                      
                      {/* Spike Waveform */}
                      <path
                        d="M 0,60 H 150 Q 165,60 175,45 T 185,90 T 195,15 T 205,105 T 215,35 T 225,60 H 400"
                        fill="none"
                        stroke="#FF1744"
                        strokeWidth="2.5"
                        strokeLinecap="round"
                        strokeLinejoin="round"
                      />
                      
                      {/* Pulsing peak markers */}
                      <circle cx="195" cy="15" r="4" fill="#FF1744" className="pulse-peak" />
                    </svg>
                    
                    {/* Spike annotation badge */}
                    <div className="absolute top-2 left-2 bg-[#FF1744]/10 text-[#FF1744] text-[8px] font-bold px-1.5 py-0.5 rounded">
                      {activeScenario === 'caught_behind' ? "SPIKE: 2.4 kHz" : "THUD: 320 Hz"}
                    </div>
                  </div>
                ) : (
                  <div className="relative">
                    <svg viewBox="0 0 400 120" className="w-full h-28 bg-[#0F263E]/5 rounded-xl border border-[#0F263E]/10 p-2">
                      <line x1="0" y1="60" x2="400" y2="60" stroke="#0F263E" strokeOpacity="0.1" strokeDasharray="4 4" />
                      
                      {/* Flat line wave */}
                      <path
                        d="M 0,60 Q 20,58 40,61 T 80,59 T 120,60 T 160,60 T 200,58 T 240,61 T 280,59 T 320,60 T 360,60 L 400,60"
                        fill="none"
                        stroke="#6B7A90"
                        strokeWidth="1.5"
                        strokeLinecap="round"
                      />
                    </svg>
                    <div className="absolute top-2 left-2 bg-[#6B7A90]/10 text-[#6B7A90] text-[8px] font-bold px-1.5 py-0.5 rounded">
                      FLATLINE
                    </div>
                  </div>
                )}

                <p className="text-xs text-[#0F263E] bg-[#E2EFE5]/40 px-3 py-2 rounded-xl border border-[#CBD5E1]/20 font-medium">
                  {scenarioData.audio}
                </p>
              </div>

              {/* Panel 3 — Geometric Path */}
              <div className="bg-white rounded-2xl border border-[#CBD5E1]/60 p-4 shadow-sm flex flex-col gap-3">
                <div className="flex justify-between items-center">
                  <h4 className="text-xs font-bold text-[#6B7A90] tracking-wider uppercase pl-0.5">📐 Ball Trajectory & Vector Analysis</h4>
                  <span className="text-[9px] px-2 py-0.5 rounded font-bold bg-[#E2EFE5] text-[#0F263E]">Visual Tracking locked</span>
                </div>

                {/* LBW Vector representation */}
                {activeScenario === 'lbw' && (
                  <svg viewBox="0 0 300 160" className="w-full h-40 bg-[#0F263E]/5 rounded-xl border border-[#0F263E]/10 p-2">
                    <polygon points="40,150 260,150 190,40 110,40" fill="#E2E8F0" stroke="#CBD5E1" strokeWidth="1" />
                    <line x1="150" y1="150" x2="150" y2="40" stroke="#94A3B8" strokeDasharray="2 2" />
                    <line x1="90" y1="60" x2="210" y2="60" stroke="#94A3B8" strokeWidth="1.5" />
                    
                    <g transform="translate(142, 25)">
                      <rect x="0" y="0" width="3" height="22" fill="#FF1744" rx="0.5" />
                      <rect x="6" y="-2" width="3" height="24" fill="#FF1744" rx="0.5" />
                      <rect x="12" y="0" width="3" height="22" fill="#FF1744" rx="0.5" />
                      <rect x="-1" y="-2" width="17" height="2" fill="#FF1744" rx="0.5" />
                    </g>
                    
                    <path d="M 60,135 Q 120,100 150,75 T 156,23" fill="none" stroke="#FF1744" strokeWidth="2.5" strokeDasharray="3 3" />
                    <circle cx="120" cy="100" r="4" fill="#00E676" />
                    <circle cx="150" cy="75" r="5" fill="#FFD600" stroke="#0F263E" strokeWidth="1" />
                    
                    <text x="126" y="104" fontSize="8" className="fill-[#0F263E] font-semibold">Pitching</text>
                    <text x="158" y="79" fontSize="8" className="fill-[#0F263E] font-semibold">Impact</text>
                  </svg>
                )}

                {/* Caught Behind Vector representation */}
                {activeScenario === 'caught_behind' && (
                  <svg viewBox="0 0 300 160" className="w-full h-40 bg-[#0F263E]/5 rounded-xl border border-[#0F263E]/10 p-2">
                    <defs>
                      <pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse">
                        <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#0F263E" strokeWidth="0.5" strokeOpacity="0.05" />
                      </pattern>
                    </defs>
                    <rect width="100%" height="100%" fill="url(#grid)" />
                    
                    <path d="M 80,10 L 110,10 L 140,150 L 110,150 Z" fill="#D97706" stroke="#B45309" strokeWidth="2" />
                    <path d="M 110,10 L 140,150" stroke="#F59E0B" strokeWidth="1.5" />
                    <circle cx="132" cy="80" r="10" fill="#FF1744" stroke="#7F1D1D" strokeWidth="1.5" />
                    <path d="M 125,75 Q 132,80 139,85" fill="none" stroke="#FFFFFF" strokeWidth="1.5" strokeDasharray="2 1" />
                    
                    {/* Ripple glow effect */}
                    <circle cx="125" cy="80" r="16" fill="none" stroke="#FFD600" strokeWidth="2" strokeDasharray="3 3" />
                    <circle cx="125" cy="80" r="24" fill="none" stroke="#00E676" strokeWidth="1" strokeDasharray="4 2" />
                    <circle cx="123" cy="80" r="3" fill="#00E676" />
                  </svg>
                )}

                {/* Clean Beat Vector representation */}
                {activeScenario === 'clean_beat' && (
                  <svg viewBox="0 0 300 160" className="w-full h-40 bg-[#0F263E]/5 rounded-xl border border-[#0F263E]/10 p-2">
                    <defs>
                      <pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse">
                        <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#0F263E" strokeWidth="0.5" strokeOpacity="0.05" />
                      </pattern>
                    </defs>
                    <rect width="100%" height="100%" fill="url(#grid)" />
                    
                    <path d="M 80,10 L 110,10 L 140,150 L 110,150 Z" fill="#D97706" stroke="#B45309" strokeWidth="2" opacity="0.8" />
                    <path d="M 110,10 L 140,150" stroke="#F59E0B" strokeWidth="1.5" opacity="0.8" />
                    <circle cx="160" cy="80" r="10" fill="#FF1744" stroke="#7F1D1D" strokeWidth="1.5" />
                    <path d="M 153,75 Q 160,80 167,85" fill="none" stroke="#FFFFFF" strokeWidth="1.5" strokeDasharray="2 1" />
                    
                    {/* Visual gap ruler */}
                    <line x1="125" y1="80" x2="150" y2="80" stroke="#0F263E" strokeWidth="1.5" />
                    <line x1="125" y1="75" x2="125" y2="85" stroke="#0F263E" strokeWidth="1.5" />
                    <line x1="150" y1="75" x2="150" y2="85" stroke="#0F263E" strokeWidth="1.5" />
                    
                    <rect x="127" y="55" width="28" height="15" fill="#FFFFFF" rx="3" stroke="#CBD5E1" strokeWidth="0.5" />
                    <text x="130" y="66" fontSize="8" className="fill-[#0F263E] font-bold">14px</text>
                    
                    <g transform="translate(180, 20)">
                      <rect x="0" y="0" width="45" height="16" fill="#00E676" rx="3" />
                      <text x="7" y="11" fontSize="9" className="fill-[#0F263E] font-bold">CLEAN GAP</text>
                    </g>
                  </svg>
                )}

                <p className="text-xs text-[#0F263E] bg-[#E2EFE5]/40 px-3 py-2 rounded-xl border border-[#CBD5E1]/20 font-medium">
                  {scenarioData.visual}
                </p>
              </div>

              {/* Panel 4 — Premium Analytics Lock */}
              <div className="bg-white rounded-2xl border border-[#FFD600]/80 p-5 shadow-sm relative overflow-hidden flex flex-col justify-between">
                
                {/* Yellow lock top strip */}
                <div className="absolute top-0 inset-x-0 h-1 bg-[#FFD600]"></div>
                
                {/* Header */}
                <div className="flex items-center gap-2 mb-2">
                  <span className="text-[#FFD600] text-sm">🔒</span>
                  <h4 className="text-xs font-bold text-[#0F263E] tracking-wider uppercase">Advanced Pitch & Spin Analytics</h4>
                </div>

                {/* Blurred Content Underneath */}
                <div className="my-3 filter blur-[4px] pointer-events-none select-none text-[10px] text-[#6B7A90] leading-relaxed">
                  <p>🏏 Spin Axis Rotation: 242.4 rad/s | Drift Vector: +2.4°</p>
                  <p>📈 Degradation Heatmap: Wear point at 1.4m from batting crease</p>
                  <p>📐 Seam Deviation: 1.1° post-bounce lateral deviation (Seam Position: 12-o-clock)</p>
                </div>

                {/* CTA overlay button */}
                <div className="mt-2 flex justify-between items-center z-10">
                  <p className="text-[10px] text-[#6B7A90] max-w-[200px]">Unlock tracking degradation heatmaps, drift vectors & seam positions</p>
                  <button 
                    onClick={() => setShowModal(true)}
                    className="hover-lift bg-[#FFD600] text-[#0F263E] text-[10px] font-bold px-3 py-2 rounded-xl flex items-center gap-1.5 shadow-sm whitespace-nowrap"
                  >
                    🌟 Unlock Pro Analytics — ₹499/mo
                  </button>
                </div>
              </div>

            </section>

            {/* ZONE 3: VERDICT & CAPTURE (Right, 30%) */}
            <section className="w-[30%] flex flex-col gap-4 overflow-y-auto custom-scrollbar pr-1">
              
              {/* 3A. Stadium Flash Banner */}
              {scenarioData.verdict === "OUT" ? (
                <div className="bg-[#FF1744] text-white p-5 shadow-md flex flex-col relative overflow-hidden">
                  {/* Decorative status warning lines */}
                  <div className="absolute top-0 right-0 w-24 h-full bg-black/5 skew-x-12 pointer-events-none"></div>
                  
                  <span className="text-xs font-bold tracking-wider font-barlow text-white/80">🚨 OFFICIAL DECISION</span>
                  <h2 className="text-3xl font-extrabold font-barlow tracking-wider leading-none mt-1">OUT</h2>
                  <p className="text-xs font-bold text-white/95 uppercase tracking-wide mt-1">{scenarioData.verdictType} CONFIRMED</p>
                </div>
              ) : (
                <div className="bg-[#00E676] text-[#0F263E] p-5 shadow-md flex flex-col relative overflow-hidden">
                  <div className="absolute top-0 right-0 w-24 h-full bg-white/10 skew-x-12 pointer-events-none"></div>
                  
                  <span className="text-xs font-bold tracking-wider font-barlow text-[#0F263E]/80">🎉 OFFICIAL DECISION</span>
                  <h2 className="text-3xl font-extrabold font-barlow tracking-wider leading-none mt-1">NOT OUT</h2>
                  <p className="text-xs font-bold text-[#0F263E] uppercase tracking-wide mt-1">{scenarioData.verdictType} REVIEWED</p>
                </div>
              )}

              {/* Scenario message */}
              <div className="bg-white rounded-2xl border border-[#CBD5E1]/60 p-4 shadow-sm -mt-2">
                <p className="text-xs text-[#0F263E] font-semibold leading-relaxed">
                  {scenarioData.message}
                </p>
                <p className="text-[10px] text-[#6B7A90] font-semibold mt-1">
                  {scenarioData.temporal}
                </p>
              </div>

              {/* 3B. Moment of Truth Frame */}
              <div className="bg-white rounded-2xl border border-[#CBD5E1]/60 p-4 shadow-sm flex flex-col gap-3">
                <h4 className="text-xs font-bold text-[#6B7A90] tracking-wider uppercase pl-0.5">🎬 Decision Frame Lock — Frame {scenarioData.frameIndex}</h4>
                
                {activeScenario === 'caught_behind' && (
                  <div className="w-full">
                    <svg viewBox="0 0 350 200" className="w-full h-48 bg-[#0B1E33] rounded-xl border-2 border-[#1E293B] overflow-hidden relative">
                      <circle cx="50" cy="50" r="100" fill="#0F263E" opacity="0.3" />
                      <rect x="10" y="10" width="330" height="180" fill="none" stroke="#475569" strokeWidth="1" strokeDasharray="3 3" />
                      <line x1="175" y1="10" x2="175" y2="190" stroke="#FF1744" strokeWidth="0.75" strokeOpacity="0.5" />
                      <line x1="10" y1="100" x2="340" y2="100" stroke="#FF1744" strokeWidth="0.75" strokeOpacity="0.5" />
                      
                      <g transform="translate(20, -10) scale(1.1)">
                        <path d="M 100,20 L 130,20 L 160,180 L 130,180 Z" fill="#92400E" stroke="#78350F" strokeWidth="2" />
                        <circle cx="148" cy="100" r="12" fill="#FF1744" />
                        <circle cx="138" cy="100" r="8" fill="#FFD600" opacity="0.6" filter="blur(2px)" />
                      </g>
                      
                      <g transform="translate(260, 20)">
                        <rect x="0" y="0" width="70" height="160" fill="#0A1520" rx="4" stroke="#1E293B" strokeWidth="1" />
                        <line x1="35" y1="0" x2="35" y2="160" stroke="#1E293B" />
                        <path d="M 35,10 L 35,60 L 25,65 L 50,70 L 15,75 L 55,80 L 30,85 L 45,90 L 35,95 L 35,150" fill="none" stroke="#FF1744" strokeWidth="1.5" />
                        <text x="6" y="15" fontSize="7" fill="#6B7A90" transform="rotate(90 6 15)">ULTRAEDGE</text>
                      </g>
                      
                      <rect x="18" y="18" width="65" height="20" fill="#FF1744" rx="2" />
                      <text x="23" y="32" fontSize="9" className="fill-white font-bold font-barlow tracking-wider">FRAME 142</text>
                      
                      <rect x="18" y="150" width="85" height="30" fill="#0F263E" rx="2" stroke="#1E293B" strokeWidth="1" />
                      <text x="24" y="163" fontSize="8" className="fill-[#00E676] font-semibold">EDGE DETECTED</text>
                      <text x="24" y="174" fontSize="7" className="fill-[#6B7A90]">CONFIDENCE: 99.8%</text>
                    </svg>
                    <p className="text-[10px] text-center text-[#6B7A90] font-semibold mt-2">Edge confirmed at frame 142</p>
                  </div>
                )}

                {activeScenario === 'lbw' && (
                  <div className="w-full">
                    <svg viewBox="0 0 350 200" className="w-full h-48 bg-[#0B1E33] rounded-xl border-2 border-[#1E293B] overflow-hidden relative">
                      <polygon points="10,200 340,200 240,80 100,80" fill="#152B3C" opacity="0.5" />
                      
                      <g transform="translate(150, 40)">
                        <rect x="0" y="20" width="6" height="75" fill="#FF1744" opacity="0.9" rx="1" />
                        <rect x="18" y="15" width="6" height="80" fill="#FF1744" opacity="0.9" rx="1" />
                        <rect x="36" y="20" width="6" height="75" fill="#FF1744" opacity="0.9" rx="1" />
                        <rect x="-2" y="15" width="46" height="5" fill="#FF1744" opacity="0.9" rx="1" />
                      </g>
                      
                      <circle cx="168" cy="45" r="10" fill="#FF1744" opacity="0.8" />
                      <path d="M 80,180 Q 130,120 168,45" fill="none" stroke="#FF1744" strokeWidth="4" strokeDasharray="5 3" opacity="0.6" />
                      
                      <g transform="translate(245, 20)">
                        <rect x="0" y="0" width="95" height="72" fill="#0A1520" rx="4" stroke="#1E293B" strokeWidth="1" />
                        <text x="6" y="14" fontSize="8" fill="#6B7A90">PITCHING</text>
                        <rect x="52" y="5" width="36" height="12" fill="#00E676" rx="2" />
                        <text x="56" y="14" fontSize="8" fill="#0F263E" fontWeight="bold">LINE</text>
                        
                        <text x="6" y="34" fontSize="8" fill="#6B7A90">IMPACT</text>
                        <rect x="52" y="25" width="36" height="12" fill="#00E676" rx="2" />
                        <text x="56" y="34" fontSize="8" fill="#0F263E" fontWeight="bold">LINE</text>
                        
                        <text x="6" y="54" fontSize="8" fill="#6B7A90">WICKETS</text>
                        <rect x="52" y="45" width="36" height="12" fill="#FF1744" rx="2" />
                        <text x="54" y="54" fontSize="8" fill="white" fontWeight="bold">HITTING</text>
                      </g>
                      
                      <rect x="18" y="18" width="65" height="20" fill="#FF1744" rx="2" />
                      <text x="23" y="32" fontSize="9" className="fill-white font-bold font-barlow tracking-wider">FRAME 289</text>
                      
                      <rect x="18" y="150" width="105" height="30" fill="#0F263E" rx="2" stroke="#1E293B" strokeWidth="1" />
                      <text x="24" y="163" fontSize="8" className="fill-[#FF1744] font-semibold">TRACKING LOCKED</text>
                      <text x="24" y="174" fontSize="7" className="fill-[#6B7A90]">PROJECTED PATH: 98.4%</text>
                    </svg>
                    <p className="text-[10px] text-center text-[#6B7A90] font-semibold mt-2">Stump impact projected at 98.4%</p>
                  </div>
                )}

                {activeScenario === 'clean_beat' && (
                  <div className="w-full">
                    <svg viewBox="0 0 350 200" className="w-full h-48 bg-[#0B1E33] rounded-xl border-2 border-[#1E293B] overflow-hidden relative">
                      <line x1="175" y1="10" x2="175" y2="190" stroke="#FFD600" strokeWidth="0.75" strokeOpacity="0.4" strokeDasharray="2 2" />
                      <line x1="10" y1="100" x2="340" y2="100" stroke="#FFD600" strokeWidth="0.75" strokeOpacity="0.4" strokeDasharray="2 2" />
                      
                      <g transform="translate(10, -10) scale(1.1)">
                        <path d="M 100,20 L 130,20 L 160,180 L 130,180 Z" fill="#92400E" stroke="#78350F" strokeWidth="2" opacity="0.8" />
                        <circle cx="185" cy="100" r="12" fill="#FF1744" />
                        <line x1="148" y1="100" x2="173" y2="100" stroke="#00E676" strokeWidth="2" />
                        <line x1="148" y1="95" x2="148" y2="105" stroke="#00E676" strokeWidth="2" />
                        <line x1="173" y1="95" x2="173" y2="105" stroke="#00E676" strokeWidth="2" />
                      </g>
                      
                      <g transform="translate(260, 20)">
                        <rect x="0" y="0" width="70" height="160" fill="#0A1520" rx="4" stroke="#1E293B" strokeWidth="1" />
                        <line x1="35" y1="0" x2="35" y2="160" stroke="#1E293B" />
                        <path d="M 35,10 Q 34,20 36,30 T 35,50 T 35,70 T 34,90 T 36,110 T 35,130 L 35,150" fill="none" stroke="#6B7A90" strokeWidth="1.5" />
                        <text x="6" y="15" fontSize="7" fill="#6B7A90" transform="rotate(90 6 15)">ULTRAEDGE</text>
                      </g>
                      
                      <rect x="18" y="18" width="58" height="20" fill="#00E676" rx="2" />
                      <text x="23" y="32" fontSize="9" className="fill-[#0F263E] font-bold font-barlow tracking-wider">FRAME 67</text>
                      
                      <rect x="18" y="150" width="105" height="30" fill="#0F263E" rx="2" stroke="#1E293B" strokeWidth="1" />
                      <text x="24" y="163" fontSize="8" className="fill-[#00E676] font-semibold">NO EDGE DETECTED</text>
                      <text x="24" y="174" fontSize="7" className="fill-[#6B7A90]">GAP MEASURED: 14px</text>
                    </svg>
                    <p className="text-[10px] text-center text-[#6B7A90] font-semibold mt-2">14-pixel clearance. Safe!</p>
                  </div>
                )}

              </div>

              {/* 3C. Export Action Group */}
              <div className="flex flex-col gap-2 mt-auto">
                <button 
                  onClick={() => showToast("✅ Saved! (Low-res preview downloaded)")}
                  className="hover-lift bg-white border border-[#0F263E] text-[#0F263E] font-bold text-xs py-3 rounded-xl shadow-sm cursor-pointer"
                >
                  💾 Save Decision Capture (Free)
                </button>
                <button 
                  onClick={() => setShowModal(true)}
                  className="hover-lift bg-[#00E676] text-[#0F263E] font-extrabold text-xs py-3.5 rounded-xl shadow-md border-2 border-transparent animate-border-pulse cursor-pointer"
                >
                  🎬 Export Broadcast-Ready 4K Clip (Pro)
                </button>
              </div>

            </section>
          </>
        )}

      </main>

      {/* PRO MODAL - UPGRADE OVERLAY */}
      {showModal && (
        <div 
          className="fixed inset-0 bg-[#0F263E]/70 backdrop-blur-sm z-50 flex items-center justify-center p-4 transition-all duration-300"
          onClick={() => setShowModal(false)}
        >
          <div 
            className="bg-white rounded-2xl border-2 border-[#FFD600] w-full max-w-md p-7 shadow-2xl relative animate-in fade-in zoom-in duration-200"
            onClick={(e) => e.stopPropagation()} // Prevent closing when clicking inside
          >
            {/* Close Button */}
            <button 
              onClick={() => setShowModal(false)}
              className="absolute top-4 right-4 text-xl text-[#6B7A90] hover:text-[#0F263E] cursor-pointer"
            >
              ✕
            </button>

            {/* Header */}
            <div className="text-center mb-6">
              <span className="text-4xl">⚡</span>
              <h2 className="text-2xl font-bold font-barlow tracking-wider text-[#0F263E] mt-2">Upgrade to CricFlow Pro</h2>
              <div className="bg-[#FFD600]/20 text-[#0F263E] border border-[#FFD600] rounded-xl py-1.5 px-3 inline-block font-bold text-sm mt-3">
                ₹499 / month <span className="text-xs text-[#6B7A90]">($5.99 USD)</span>
              </div>
            </div>

            {/* Benefit List */}
            <div className="flex flex-col gap-3.5 mb-6 text-sm">
              <div className="flex items-start gap-2.5">
                <span className="text-[#00E676] font-bold">✓</span>
                <p className="font-semibold text-[#0F263E]">Unlimited automated match reviews</p>
              </div>
              <div className="flex items-start gap-2.5">
                <span className="text-[#00E676] font-bold">✓</span>
                <p className="font-semibold text-[#0F263E]">Advanced spin & seam analytics (real-time)</p>
              </div>
              <div className="flex items-start gap-2.5">
                <span className="text-[#00E676] font-bold">✓</span>
                <p className="font-semibold text-[#0F263E]">Watermark-free 4K broadcast exports</p>
              </div>
              <div className="flex items-start gap-2.5">
                <span className="text-[#00E676] font-bold">✓</span>
                <p className="font-semibold text-[#0F263E]">Priority edge-compute processing</p>
              </div>
              <div className="flex items-start gap-2.5">
                <span className="text-[#00E676] font-bold">✓</span>
                <p className="font-semibold text-[#0F263E]">Multi-match batch scanning</p>
              </div>
            </div>

            {/* CTA Actions */}
            <div className="flex flex-col gap-2">
              <button 
                onClick={() => {
                  setShowModal(false);
                  showToast("🚀 Pro Membership Activated! Welcome to CricFlow Pro.");
                }}
                className="hover-lift bg-[#00E676] text-[#0F263E] font-bold text-sm py-3 rounded-xl shadow-md w-full cursor-pointer text-center"
              >
                🚀 Start Pro — ₹499/mo
              </button>
              <button 
                onClick={() => setShowModal(false)}
                className="hover-lift text-xs text-[#6B7A90] font-semibold hover:text-[#0F263E] py-2 w-full cursor-pointer text-center"
              >
                Maybe later
              </button>
            </div>
          </div>
        </div>
      )}

      {/* FLOATING TOAST NOTIFICATION */}
      {toastMessage && (
        <div className="fixed bottom-6 right-6 bg-[#0F263E] text-white border border-[#CBD5E1]/20 px-5 py-3 rounded-xl shadow-xl flex items-center gap-3 z-50 animate-in fade-in slide-in-from-bottom-5 duration-200">
          <span className="text-sm font-semibold">{toastMessage}</span>
        </div>
      )}
    </div>
  );
}
