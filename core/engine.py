class CricFlowEngine:
    @staticmethod
    def get_welcome_stadium() -> str:
        """
        Generates an animated top-down SVG stadium field mapping AI scanning vectors.
        """
        svg = """
        <svg viewBox="0 0 500 350" style="width:100%; max-width:440px; height:auto; background:none;">
            <!-- Outer Boundary -->
            <ellipse cx="250" cy="175" rx="220" ry="150" fill="none" stroke="#0F263E" stroke-opacity="0.1" stroke-width="3" />
            <ellipse cx="250" cy="175" rx="220" ry="150" fill="none" stroke="#FFD600" stroke-opacity="0.5" stroke-width="1.5" stroke-dasharray="8 6" />
            
            <!-- 30 Yard Circle -->
            <ellipse cx="250" cy="175" rx="140" ry="95" fill="none" stroke="#0F263E" stroke-opacity="0.08" stroke-width="2" />
            
            <!-- Pitch in the Center -->
            <rect x="235" y="125" width="30" height="100" fill="#CBD5E1" fill-opacity="0.6" stroke="#0F263E" stroke-opacity="0.3" stroke-width="1.5" rx="2" />
            <line x1="235" y1="135" x2="265" y2="135" stroke="#0F263E" stroke-opacity="0.3" stroke-width="1" />
            <line x1="235" y1="215" x2="265" y2="215" stroke="#0F263E" stroke-opacity="0.3" stroke-width="1" />
            
            <!-- Creases -->
            <line x1="240" y1="135" x2="240" y2="125" stroke="#FF1744" stroke-opacity="0.5" stroke-width="1" />
            <line x1="260" y1="135" x2="260" y2="125" stroke="#FF1744" stroke-opacity="0.5" stroke-width="1" />
            <line x1="240" y1="215" x2="240" y2="225" stroke="#FF1744" stroke-opacity="0.5" stroke-width="1" />
            <line x1="260" y1="215" x2="260" y2="225" stroke="#FF1744" stroke-opacity="0.5" stroke-width="1" />
            
            <!-- Radar Scanning sweep (Pulsing ring) -->
            <ellipse cx="250" cy="175" rx="10" ry="7" fill="none" stroke="#FFD600" stroke-width="2">
                <animate attributeName="rx" values="10;210;10" dur="5s" repeatCount="indefinite" />
                <animate attributeName="ry" values="7;145;7" dur="5s" repeatCount="indefinite" />
                <animate attributeName="opacity" values="0.8;0;0.8" dur="5s" repeatCount="indefinite" />
            </ellipse>
            
            <!-- Rotating Scanning Beam -->
            <line x1="250" y1="175" x2="470" y2="175" stroke="#FF1744" stroke-width="1.5" stroke-opacity="0.35">
                <animateTransform 
                    attributeName="transform" 
                    type="rotate" 
                    from="0 250 175" 
                    to="360 250 175" 
                    dur="7s" 
                    repeatCount="indefinite" 
                />
            </line>
            
            <!-- Fielder dots and radar trackers -->
            <circle cx="120" cy="90" r="4" fill="#0F263E" opacity="0.7" />
            <circle cx="120" cy="90" r="10" fill="none" stroke="#0F263E" stroke-width="0.5" opacity="0.3" />
            <circle cx="380" cy="260" r="4" fill="#0F263E" opacity="0.7" />
            <circle cx="380" cy="260" r="10" fill="none" stroke="#0F263E" stroke-width="0.5" opacity="0.3" />
            <circle cx="250" cy="40" r="5" fill="#FF1744" opacity="0.8" />
            <circle cx="250" cy="40" r="12" fill="none" stroke="#FF1744" stroke-width="0.5" opacity="0.4" />
            <circle cx="340" cy="100" r="4" fill="#0F263E" opacity="0.7" />
            <circle cx="160" cy="250" r="4" fill="#0F263E" opacity="0.7" />
            
            <!-- Text Stats -->
            <text x="20" y="330" font-family="'Barlow Condensed', sans-serif" font-size="10" font-weight="bold" fill="#0F263E" opacity="0.4">STADIUM FIELD: LIVE RADAR SCAN</text>
        </svg>
        """
        return svg

    @staticmethod
    def get_acoustic_wave(audio_data_type: str) -> str:
        """
        Generates an aesthetic SVG waveform with custom grid telemetry lines and peaks.
        """
        if audio_data_type in ["spike", "thud"]:
            color = "#FF1744"
            pulse_html = """
            <circle cx="195" cy="18" r="4" fill="#FF1744">
                <animate attributeName="r" values="3;7;3" dur="1s" repeatCount="indefinite" />
                <animate attributeName="opacity" values="1;0.3;1" dur="1s" repeatCount="indefinite" />
            </circle>
            """
            if audio_data_type == "spike":
                wave_path = "M 0,60 H 150 Q 165,60 175,45 T 185,90 T 195,18 T 205,102 T 215,35 T 225,60 H 400"
                label = "SHARP WIillow EDGE (2.4 kHz)"
                db_level = "-3.1 dB"
            else:
                wave_path = "M 0,60 H 150 Q 165,60 175,55 T 185,80 T 195,32 T 205,92 T 215,45 T 225,60 H 400"
                label = "DULL PAD CONTACT (320 Hz)"
                db_level = "-14.6 dB"
        else:
            color = "#6B7A90"
            pulse_html = ""
            wave_path = "M 0,60 Q 20,58 40,61 T 80,59 T 120,60 T 160,60 T 200,58 T 240,61 T 280,59 T 320,60 T 360,60 L 400,60"
            label = "AMBIENT CROWD NOISE"
            db_level = "-62.0 dB"

        svg = f"""
        <svg viewBox="0 0 400 120" style="width:100%; height:110px; background-color:#0F263E; border-radius:12px; border:2px solid #1E293B; padding:8px;">
            <!-- Grid Lines -->
            <line x1="0" y1="60" x2="400" y2="60" stroke="#475569" stroke-opacity="0.3" />
            <line x1="0" y1="30" x2="400" y2="30" stroke="#475569" stroke-opacity="0.15" stroke-dasharray="3 3" />
            <line x1="0" y1="90" x2="400" y2="90" stroke="#475569" stroke-opacity="0.15" stroke-dasharray="3 3" />
            <line x1="200" y1="0" x2="200" y2="120" stroke="#475569" stroke-opacity="0.3" />
            <line x1="100" y1="0" x2="100" y2="120" stroke="#475569" stroke-opacity="0.15" stroke-dasharray="3 3" />
            <line x1="300" y1="0" x2="300" y2="120" stroke="#475569" stroke-opacity="0.15" stroke-dasharray="3 3" />
            
            <!-- Live waveform -->
            <path d="{wave_path}" fill="none" stroke="{color}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" />
            {pulse_html}
            
            <!-- HUD Telemetries -->
            <rect x="6" y="6" width="130" height="14" fill="rgba(255,255,255,0.08)" rx="3" />
            <text x="10" y="16" font-family="'Barlow Condensed', sans-serif" font-weight="bold" font-size="8" fill="white" letter-spacing="0.05em">{label}</text>
            
            <rect x="350" y="6" width="44" height="14" fill="rgba(255,255,255,0.08)" rx="3" />
            <text x="354" y="16" font-family="'Barlow Condensed', sans-serif" font-weight="bold" font-size="8" fill="{color}" letter-spacing="0.05em">PEAK: {db_level}</text>
            
            <text x="6" y="112" font-family="'DM Sans', sans-serif" font-size="6" fill="#6B7A90">AUDIO TIMELINE (SYNC-LOCKED)</text>
        </svg>
        """
        return svg

    @staticmethod
    def get_geometric_path(capture_type: str) -> str:
        """
        Generates highly premium vector trajectory visuals with telemetry markers.
        """
        if capture_type == "trajectory":
            svg = """
            <svg viewBox="0 0 300 160" style="width:100%; height:140px; background-color:#0F263E; border-radius:12px; border:2px solid #1E293B; padding:8px;">
                <!-- Pitch Grid (Perspective) -->
                <polygon points="40,150 260,150 190,40 110,40" fill="#152B3C" stroke="#475569" stroke-width="1.5" stroke-opacity="0.4" />
                <line x1="150" y1="150" x2="150" y2="40" stroke="#475569" stroke-opacity="0.3" stroke-dasharray="2 2" />
                <line x1="90" y1="60" x2="210" y2="60" stroke="#475569" stroke-opacity="0.4" />
                
                <!-- Stumps Front -->
                <g transform="translate(142, 25)">
                    <rect x="0" y="0" width="3" height="22" fill="#FF1744" rx="0.5" />
                    <rect x="6" y="-2" width="3" height="24" fill="#FF1744" rx="0.5" />
                    <rect x="12" y="0" width="3" height="22" fill="#FF1744" rx="0.5" />
                    <rect x="-1" y="-2" width="17" height="2" fill="#FF1744" rx="0.5" />
                </g>
                
                <!-- Tracking Trail -->
                <path d="M 60,135 Q 120,100 150,75 T 156,23" fill="none" stroke="#FF1744" stroke-width="2.5" stroke-dasharray="3 3" />
                
                <!-- Target markers -->
                <circle cx="120" cy="100" r="4" fill="#00E676" />
                <circle cx="150" cy="75" r="5" fill="#FFD600" stroke="#0F263E" stroke-width="1" />
                
                <!-- Text elements -->
                <text x="126" y="104" font-family="'Barlow Condensed', sans-serif" font-weight="bold" font-size="7.5" fill="#00E676">PITCH: IN-LINE</text>
                <text x="158" y="79" font-family="'Barlow Condensed', sans-serif" font-weight="bold" font-size="7.5" fill="#FFD600">IMPACT: IN-LINE</text>
                
                <!-- Bottom telemetry HUD -->
                <text x="6" y="152" font-family="'Barlow Condensed', sans-serif" font-size="7.5" fill="white" font-weight="bold" opacity="0.6">HAWKEYE PREDICTIVE INTERPOLATION</text>
            </svg>
            """
        elif capture_type == "bat_edge":
            svg = """
            <svg viewBox="0 0 300 160" style="width:100%; height:140px; background-color:#0F263E; border-radius:12px; border:2px solid #1E293B; padding:8px;">
                <!-- Telemetry overlay grid -->
                <defs>
                    <pattern id="hud-grid" width="15" height="15" patternUnits="userSpaceOnUse">
                        <path d="M 15 0 L 0 0 0 15" fill="none" stroke="#475569" stroke-width="0.75" stroke-opacity="0.2" />
                    </pattern>
                </defs>
                <rect width="100%" height="100%" fill="url(#hud-grid)" />
                
                <!-- Bat silhouette -->
                <path d="M 80,10 L 110,10 L 140,150 L 110,150 Z" fill="#92400E" stroke="#78350F" stroke-width="2" />
                <path d="M 110,10 L 140,150" stroke="#D97706" stroke-width="1.5" />
                
                <!-- Ball -->
                <circle cx="132" cy="80" r="10" fill="#FF1744" stroke="#7F1D1D" stroke-width="1.5" />
                <path d="M 125,75 Q 132,80 139,85" fill="none" stroke="#FFFFFF" stroke-width="1.5" stroke-dasharray="2 1" />
                
                <!-- Rippling ripples -->
                <circle cx="125" cy="80" r="16" fill="none" stroke="#FFD600" stroke-width="2" stroke-dasharray="3 3">
                    <animate attributeName="transform" type="rotate" from="0 125 80" to="360 125 80" dur="4s" repeatCount="indefinite" />
                </circle>
                <circle cx="125" cy="80" r="24" fill="none" stroke="#00E676" stroke-width="1.5" stroke-dasharray="4 2" />
                
                <!-- Calibration telemetry crosshair -->
                <line x1="125" y1="40" x2="125" y2="120" stroke="#FF1744" stroke-opacity="0.4" stroke-width="0.5" />
                <line x1="85" y1="80" x2="165" y2="80" stroke="#FF1744" stroke-opacity="0.4" stroke-width="0.5" />
                
                <rect x="6" y="6" width="85" height="14" fill="rgba(255,255,255,0.08)" rx="3" />
                <text x="10" y="16" font-family="'Barlow Condensed', sans-serif" font-weight="bold" font-size="8" fill="#FFD600" letter-spacing="0.05em">EDGE TRACK: ON</text>
            </svg>
            """
        else:
            svg = """
            <svg viewBox="0 0 300 160" style="width:100%; height:140px; background-color:#0F263E; border-radius:12px; border:2px solid #1E293B; padding:8px;">
                <!-- Telemetry overlay grid -->
                <defs>
                    <pattern id="hud-grid" width="15" height="15" patternUnits="userSpaceOnUse">
                        <path d="M 15 0 L 0 0 0 15" fill="none" stroke="#475569" stroke-width="0.75" stroke-opacity="0.2" />
                    </pattern>
                </defs>
                <rect width="100%" height="100%" fill="url(#hud-grid)" />
                
                <!-- Bat profile -->
                <path d="M 80,10 L 110,10 L 140,150 L 110,150 Z" fill="#92400E" stroke="#78350F" stroke-width="2" opacity="0.8" />
                
                <!-- Ball -->
                <circle cx="160" cy="80" r="10" fill="#FF1744" stroke="#7F1D1D" stroke-width="1.5" />
                <path d="M 153,75 Q 160,80 167,85" fill="none" stroke="#FFFFFF" stroke-width="1.5" stroke-dasharray="2 1" />
                
                <!-- Clear gap annotation -->
                <line x1="125" y1="80" x2="150" y2="80" stroke="#00E676" stroke-width="1.5" />
                <line x1="125" y1="75" x2="125" y2="85" stroke="#00E676" stroke-width="1.5" />
                <line x1="150" y1="75" x2="150" y2="85" stroke="#00E676" stroke-width="1.5" />
                
                <rect x="127" y="55" width="28" height="15" fill="#00E676" rx="3" />
                <text x="131" y="66" font-family="'Barlow Condensed', sans-serif" font-weight="bold" font-size="8.5" fill="#0F263E">14px</text>
                
                <rect x="6" y="6" width="85" height="14" fill="rgba(255,255,255,0.08)" rx="3" />
                <text x="10" y="16" font-family="'Barlow Condensed', sans-serif" font-weight="bold" font-size="8" fill="#00E676" letter-spacing="0.05em">GAP CALIBRATED</text>
            </svg>
            """
        return svg

    @staticmethod
    def get_moment_of_truth_frame(capture_type: str) -> str:
        """
        Generates broadcast-ready decision lock frame graphics.
        """
        if capture_type == "bat_edge":
            svg = """
            <svg viewBox="0 0 350 200" style="width:100%; height:180px; background-color:#0B1E33; border-radius:12px; border:2px solid #1E293B; overflow:hidden;">
                <!-- Telemetry overlay grid -->
                <rect x="10" y="10" width="330" height="180" fill="none" stroke="#475569" stroke-width="1" stroke-dasharray="3 3" />
                
                <!-- Crosshairs -->
                <line x1="175" y1="10" x2="175" y2="190" stroke="#FF1744" stroke-width="0.75" stroke-opacity="0.4" />
                <line x1="10" y1="100" x2="340" y2="100" stroke="#FF1744" stroke-width="0.75" stroke-opacity="0.4" />
                
                <!-- Camera view corners -->
                <path d="M 12 25 L 12 12 L 25 12" fill="none" stroke="white" stroke-width="2" />
                <path d="M 338 25 L 338 12 L 325 12" fill="none" stroke="white" stroke-width="2" />
                <path d="M 12 175 L 12 188 L 25 188" fill="none" stroke="white" stroke-width="2" />
                <path d="M 338 175 L 338 188 L 325 188" fill="none" stroke="white" stroke-width="2" />
                
                <g transform="translate(20, -10) scale(1.1)">
                    <path d="M 100,20 L 130,20 L 160,180 L 130,180 Z" fill="#92400E" stroke="#78350F" stroke-width="2" />
                    <circle cx="148" cy="100" r="12" fill="#FF1744" />
                    <circle cx="138" cy="100" r="8" fill="#FFD600" opacity="0.6" filter="blur(2px)" />
                </g>
                
                <!-- Wave Side Inset -->
                <g transform="translate(265, 20)">
                    <rect x="0" y="0" width="65" height="160" fill="#0A1520" rx="4" stroke="#1E293B" stroke-width="1" />
                    <line x1="32" y1="0" x2="32" y2="160" stroke="#1E293B" />
                    <path d="M 32,10 L 32,60 L 22,65 L 47,70 L 12,75 L 52,80 L 27,85 L 42,90 L 32,95 L 32,150" fill="none" stroke="#FF1744" stroke-width="1.5" />
                    <text x="6" y="15" font-family="'Barlow Condensed', sans-serif" font-weight="bold" font-size="7" fill="#6B7A90" transform="rotate(90 6 15)">ULTRAEDGE</text>
                </g>
                
                <!-- Banners -->
                <rect x="18" y="18" width="60" height="18" fill="#FF1744" rx="2" />
                <text x="22" y="30" font-family="'Barlow Condensed', sans-serif" font-size="9" font-weight="bold" fill="white">FRAME 142</text>
                
                <rect x="18" y="154" width="85" height="28" fill="#0F263E" rx="2" stroke="#1E293B" stroke-width="1" />
                <text x="24" y="165" font-family="'DM Sans', sans-serif" font-size="7.5" font-weight="bold" fill="#00E676">EDGE DETECTED</text>
                <text x="24" y="175" font-family="'DM Sans', sans-serif" font-size="6" fill="#6B7A90">CONFIDENCE: 99.8%</text>
                
                <!-- Blinking Rec indicator -->
                <circle cx="230" cy="26" r="3" fill="#FF1744">
                    <animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite" />
                </circle>
                <text x="238" y="29" font-family="'Barlow Condensed', sans-serif" font-size="8" font-weight="bold" fill="white">LOCKED</text>
            </svg>
            """
        elif transform_path := capture_type == "trajectory":
            svg = """
            <svg viewBox="0 0 350 200" style="width:100%; height:180px; background-color:#0B1E33; border-radius:12px; border:2px solid #1E293B; overflow:hidden;">
                <!-- Perspective Field -->
                <polygon points="10,200 340,200 240,80 100,80" fill="#152B3C" opacity="0.5" />
                
                <!-- Camera view corners -->
                <path d="M 12 25 L 12 12 L 25 12" fill="none" stroke="white" stroke-width="2" />
                <path d="M 338 25 L 338 12 L 325 12" fill="none" stroke="white" stroke-width="2" />
                <path d="M 12 175 L 12 188 L 25 188" fill="none" stroke="white" stroke-width="2" />
                <path d="M 338 175 L 338 188 L 325 188" fill="none" stroke="white" stroke-width="2" />
                
                <!-- Wickets in 3D -->
                <g transform="translate(150, 40)">
                    <rect x="0" y="20" width="6" height="75" fill="#FF1744" opacity="0.9" rx="1" />
                    <rect x="18" y="15" width="6" height="80" fill="#FF1744" opacity="0.9" rx="1" />
                    <rect x="36" y="20" width="6" height="75" fill="#FF1744" opacity="0.9" rx="1" />
                    <rect x="-2" y="15" width="46" height="5" fill="#FF1744" opacity="0.9" rx="1" />
                </g>
                
                <!-- Projection curves -->
                <circle cx="168" cy="45" r="10" fill="#FF1744" opacity="0.8" />
                <path d="M 80,180 Q 130,120 168,45" fill="none" stroke="#FF1744" stroke-width="4" stroke-dasharray="5 3" opacity="0.6" />
                
                <!-- Hawkeye side HUD -->
                <g transform="translate(242, 20)">
                    <rect x="0" y="0" width="95" height="72" fill="#0A1520" rx="4" stroke="#1E293B" stroke-width="1" />
                    <text x="6" y="14" font-family="'DM Sans', sans-serif" font-size="8" fill="#6B7A90">PITCHING</text>
                    <rect x="52" y="5" width="36" height="12" fill="#00E676" rx="2" />
                    <text x="56" y="14" font-family="'DM Sans', sans-serif" font-size="8" font-weight="bold" fill="#0F263E">LINE</text>
                    
                    <text x="6" y="34" font-family="'DM Sans', sans-serif" font-size="8" fill="#6B7A90">IMPACT</text>
                    <rect x="52" y="25" width="36" height="12" fill="#00E676" rx="2" />
                    <text x="56" y="34" font-family="'DM Sans', sans-serif" font-size="8" font-weight="bold" fill="#0F263E">LINE</text>
                    
                    <text x="6" y="54" font-family="'DM Sans', sans-serif" font-size="8" fill="#6B7A90">WICKETS</text>
                    <rect x="52" y="45" width="36" height="12" fill="#FF1744" rx="2" />
                    <text x="54" y="54" font-family="'DM Sans', sans-serif" font-size="8" font-weight="bold" fill="white">HITTING</text>
                </g>
                
                <!-- Banners -->
                <rect x="18" y="18" width="60" height="18" fill="#FF1744" rx="2" />
                <text x="22" y="30" font-family="'Barlow Condensed', sans-serif" font-size="9" font-weight="bold" fill="white">FRAME 289</text>
                
                <rect x="18" y="154" width="105" height="28" fill="#0F263E" rx="2" stroke="#1E293B" stroke-width="1" />
                <text x="24" y="165" font-family="'DM Sans', sans-serif" font-size="8" font-weight="bold" fill="#FF1744">TRACKING LOCKED</text>
                <text x="24" y="175" font-family="'DM Sans', sans-serif" font-size="7" fill="#6B7A90">PROJECTED PATH: 98.4%</text>
                
                <!-- Blinking rec -->
                <circle cx="210" cy="26" r="3" fill="#FF1744">
                    <animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite" />
                </circle>
                <text x="218" y="29" font-family="'Barlow Condensed', sans-serif" font-size="8" font-weight="bold" fill="white">LOCKED</text>
            </svg>
            """
        else:
            svg = """
            <svg viewBox="0 0 350 200" style="width:100%; height:180px; background-color:#0B1E33; border-radius:12px; border:2px solid #1E293B; overflow:hidden;">
                <!-- Grid -->
                <line x1="175" y1="10" x2="175" y2="190" stroke="#FFD600" stroke-width="0.75" stroke-opacity="0.3" stroke-dasharray="2 2" />
                <line x1="10" y1="100" x2="340" y2="100" stroke="#FFD600" stroke-width="0.75" stroke-opacity="0.3" stroke-dasharray="2 2" />
                
                <!-- Camera view corners -->
                <path d="M 12 25 L 12 12 L 25 12" fill="none" stroke="white" stroke-width="2" />
                <path d="M 338 25 L 338 12 L 325 12" fill="none" stroke="white" stroke-width="2" />
                <path d="M 12 175 L 12 188 L 25 188" fill="none" stroke="white" stroke-width="2" />
                <path d="M 338 175 L 338 188 L 325 188" fill="none" stroke="white" stroke-width="2" />
                
                <g transform="translate(10, -10) scale(1.1)">
                    <path d="M 100,20 L 130,20 L 160,180 L 130,180 Z" fill="#92400E" stroke="#78350F" stroke-width="2" opacity="0.8" />
                    <circle cx="185" cy="100" r="12" fill="#FF1744" />
                    <line x1="148" y1="100" x2="173" y2="100" stroke="#00E676" stroke-width="2" />
                    <line x1="148" y1="95" x2="148" y2="105" stroke="#00E676" stroke-width="2" />
                    <line x1="173" y1="95" x2="173" y2="105" stroke="#00E676" stroke-width="2" />
                </g>
                
                <!-- Flat wave inset -->
                <g transform="translate(265, 20)">
                    <rect x="0" y="0" width="65" height="160" fill="#0A1520" rx="4" stroke="#1E293B" stroke-width="1" />
                    <line x1="32" y1="0" x2="32" y2="160" stroke="#1E293B" />
                    <path d="M 32,10 Q 31,20 33,30 T 32,50 T 32,70 T 31,90 T 33,110 T 32,130 L 32,150" fill="none" stroke="#6B7A90" stroke-width="1.5" />
                    <text x="6" y="15" font-family="'Barlow Condensed', sans-serif" font-weight="bold" font-size="7" fill="#6B7A90" transform="rotate(90 6 15)">ULTRAEDGE</text>
                </g>
                
                <!-- Banners -->
                <rect x="18" y="18" width="54" height="18" fill="#00E676" rx="2" />
                <text x="22" y="30" font-family="'Barlow Condensed', sans-serif" font-size="9" font-weight="bold" fill="#0F263E">FRAME 67</text>
                
                <rect x="18" y="154" width="105" height="28" fill="#0F263E" rx="2" stroke="#1E293B" stroke-width="1" />
                <text x="24" y="165" font-family="'DM Sans', sans-serif" font-size="8" font-weight="bold" fill="#00E676">NO EDGE DETECTED</text>
                <text x="24" y="175" font-family="'DM Sans', sans-serif" font-size="7" fill="#6B7A90">GAP MEASURED: 14px</text>
                
                <!-- Rec -->
                <circle cx="210" cy="26" r="3" fill="#00E676">
                    <animate attributeName="opacity" values="1;0;1" dur="1.5s" repeatCount="indefinite" />
                </circle>
                <text x="218" y="29" font-family="'Barlow Condensed', sans-serif" font-size="8" font-weight="bold" fill="white">SAFE</text>
            </svg>
            """
        return svg

    @staticmethod
    def generate_pdf_report(scenario_data: dict) -> bytes:
        """
        Compiles a professional PDF report containing the AI decision, 
        OCR metadata, and officiating comments.
        """
        import io
        from reportlab.lib.pagesizes import letter
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib import colors

        buffer = io.BytesIO()
        doc = SimpleDocTemplate(
            buffer,
            pagesize=letter,
            rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36
        )
        story = []
        styles = getSampleStyleSheet()

        # Custom paragraph styles
        title_style = ParagraphStyle(
            'ReportTitle',
            parent=styles['Heading1'],
            fontName='Helvetica-Bold',
            fontSize=22,
            leading=26,
            textColor=colors.HexColor('#0F263E'),
            spaceAfter=15
        )
        subtitle_style = ParagraphStyle(
            'ReportSubtitle',
            parent=styles['Normal'],
            fontName='Helvetica',
            fontSize=10,
            textColor=colors.HexColor('#6B7A90'),
            spaceAfter=20
        )
        section_style = ParagraphStyle(
            'ReportSection',
            parent=styles['Heading2'],
            fontName='Helvetica-Bold',
            fontSize=14,
            leading=18,
            textColor=colors.HexColor('#0F263E'),
            spaceBefore=10,
            spaceAfter=8
        )
        body_style = ParagraphStyle(
            'ReportBody',
            parent=styles['Normal'],
            fontName='Helvetica',
            fontSize=10,
            leading=14,
            textColor=colors.HexColor('#0F263E'),
            spaceAfter=8
        )
        verdict_style = ParagraphStyle(
            'ReportVerdict',
            parent=styles['Normal'],
            fontName='Helvetica-Bold',
            fontSize=16,
            textColor=colors.HexColor('#FFFFFF'),
            alignment=1
        )

        story.append(Paragraph("CRICFLOW AI OFFICIATING REPORT", title_style))
        story.append(Paragraph("Generated: 2026-05-24 | System Status: Calibrated // MATCH OFFICIALS DOCKET", subtitle_style))
        story.append(Spacer(1, 10))

        verdict_color = '#FF1744' if scenario_data["decision"] == "OUT" else '#00E676'
        verdict_text = f"DECISION VERDICT: {scenario_data['decision']}"
        
        verdict_data = [[Paragraph(verdict_text, verdict_style)]]
        verdict_table = Table(verdict_data, colWidths=[540])
        verdict_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor(verdict_color)),
            ('PADDING', (0,0), (-1,-1), 12),
            ('ALIGN', (0,0), (-1,-1), 'CENTER'),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ]))
        story.append(verdict_table)
        story.append(Spacer(1, 15))

        details_data = [
            [Paragraph("<b>PARAMETER</b>", body_style), Paragraph("<b>ANALYSIS FEEDBACK VALUE</b>", body_style)],
            [Paragraph("Scenario ID", body_style), Paragraph(scenario_data["id"], body_style)],
            [Paragraph("Match Context", body_style), Paragraph(scenario_data["ocr_state"], body_style)],
            [Paragraph("Acoustic Spectrogram", body_style), Paragraph(scenario_data["audio_desc"], body_style)],
            [Paragraph("Geometric Tracking", body_style), Paragraph(scenario_data["visual_desc"], body_style)],
            [Paragraph("Temporal Alignment", body_style), Paragraph(scenario_data["time_desc"], body_style)],
            [Paragraph("Referee Comments", body_style), Paragraph(scenario_data["chat_msg"], body_style)]
        ]
        details_table = Table(details_data, colWidths=[140, 400])
        details_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#E2EFE5')),
            ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
            ('PADDING', (0,0), (-1,-1), 8),
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ]))
        story.append(Paragraph("Officiating Telemetry Parameters", section_style))
        story.append(details_table)
        story.append(Spacer(1, 20))

        sig_data = [
            [Paragraph("Prepared by: CricFlow AI Core Engine v2.4", subtitle_style), 
             Paragraph("Verified by: Match Referee officiating Board", subtitle_style)]
        ]
        sig_table = Table(sig_data, colWidths=[270, 270])
        sig_table.setStyle(TableStyle([
            ('LINEABOVE', (0,0), (-1,-1), 0.5, colors.HexColor('#6B7A90')),
            ('PADDING', (0,0), (-1,-1), 10),
        ]))
        story.append(Spacer(1, 40))
        story.append(sig_table)

        doc.build(story)
        buffer.seek(0)
        return buffer.getvalue()

    @staticmethod
    def generate_html_report(scenario_data: dict) -> str:
        """
        Generates a beautiful print-ready HTML page representing the match report.
        """
        verdict_color = '#FF1744' if scenario_data["decision"] == "OUT" else '#00E676'
        verdict_text_color = 'white' if scenario_data["decision"] == "OUT" else '#0F263E'
        
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                @import url('https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700;900&family=DM+Sans:wght@400;500;700&display=swap');
                body {{
                    font-family: 'DM Sans', sans-serif;
                    color: #0F263E;
                    padding: 40px;
                    background-color: #FFFFFF;
                }}
                .title {{
                    font-family: 'Barlow Condensed', sans-serif;
                    font-size: 28px;
                    font-weight: 900;
                    margin-bottom: 5px;
                    letter-spacing: 0.05em;
                }}
                .subtitle {{
                    font-size: 11px;
                    color: #6B7A90;
                    margin-bottom: 25px;
                    font-weight: bold;
                    letter-spacing: 0.02em;
                }}
                .verdict-banner {{
                    background-color: {verdict_color};
                    color: {verdict_text_color};
                    padding: 15px 20px;
                    border-radius: 12px;
                    font-family: 'Barlow Condensed', sans-serif;
                    font-size: 20px;
                    font-weight: 900;
                    margin-bottom: 25px;
                    letter-spacing: 0.05em;
                }}
                table {{
                    width: 100%;
                    border-collapse: collapse;
                    margin-top: 15px;
                }}
                th, td {{
                    padding: 12px 15px;
                    text-align: left;
                    border-bottom: 1px solid #E2E8F0;
                    font-size: 13px;
                }}
                th {{
                    background-color: #E2EFE5;
                    font-weight: bold;
                }}
                td:first-child {{
                    font-weight: bold;
                    color: #6B7A90;
                    width: 200px;
                }}
                .section-header {{
                    font-family: 'Barlow Condensed', sans-serif;
                    font-size: 18px;
                    font-weight: bold;
                    margin-top: 30px;
                    letter-spacing: 0.05em;
                }}
                .footer {{
                    margin-top: 60px;
                    border-top: 1px solid #CBD5E1;
                    padding-top: 20px;
                    display: flex;
                    justify-content: space-between;
                    font-size: 11px;
                    color: #6B7A90;
                    font-weight: bold;
                }}
            </style>
        </head>
        <body>
            <div class="title">CRICFLOW AI OFFICIATING REPORT</div>
            <div class="subtitle">SYSTEM CALIBRATED // IPL MATCH OFFICIAL RECORD</div>
            
            <div class="verdict-banner">
                DECISION VERDICT: {scenario_data["decision"]} (CONFIRMED)
            </div>
            
            <div class="section-header">Officiating Telemetry Parameters</div>
            <table>
                <thead>
                    <tr>
                        <th>Parameter</th>
                        <th>Analysis Feedback Value</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td>Scenario ID</td>
                        <td>{scenario_data["id"]}</td>
                    </tr>
                    <tr>
                        <td>Match Context</td>
                        <td>{scenario_data["ocr_state"]}</td>
                    </tr>
                    <tr>
                        <td>Acoustic Spectrogram</td>
                        <td>{scenario_data["audio_desc"]}</td>
                    </tr>
                    <tr>
                        <td>Geometric Tracking</td>
                        <td>{scenario_data["visual_desc"]}</td>
                    </tr>
                    <tr>
                        <td>Temporal Alignment</td>
                        <td>{scenario_data["time_desc"]}</td>
                    </tr>
                    <tr>
                        <td>Referee Comments</td>
                        <td>{scenario_data["chat_msg"]}</td>
                    </tr>
                </tbody>
            </table>
            
            <div class="footer">
                <div>Prepared by: CricFlow AI Core Engine v2.4</div>
                <div>Verified by: Match Referee officiating Board</div>
            </div>
        </body>
        </html>
        """
        return html
