SCENARIOS = {
    "caught_behind": {
        "id": "caught_behind",
        "title": "Scenario A: Definite Spike (Caught Out)",
        "decision": "OUT",
        "banner_msg": "🚨 OUT - WICKET CONFIRMED!",
        "chat_msg": "Got him! CricFlow caught a distinct edge. The batter is walking!",
        "ocr_state": "Over 14.3 | Jasprit Bumrah to Virat Kohli",
        "audio_desc": "🔊 Boom! A clear frequency spike clocked at 2.4 kHz. That's definitely leather hitting willow wood!",
        "audio_data_type": "spike",
        "visual_desc": "🔍 Frame 142 shows the ball's outer edge perfectly clipping the bat profile.",
        "time_desc": "⏱️ Super-precise! The sound wave and visual contact align within 0.8 milliseconds.",
        "capture_type": "bat_edge"
    },
    "lbw": {
        "id": "lbw",
        "title": "Scenario B: Thigh-Pad Deviation (LBW/Out)",
        "decision": "OUT",
        "banner_msg": "🚨 OUT - WICKET CONFIRMED!",
        "chat_msg": "Plumb! The trajectory projection shows this ball crashing directly into the bails. Out!",
        "ocr_state": "Over 44.1 | R. Ashwin to Steve Smith",
        "audio_desc": "🔇 A dull, low thud heard at 320 Hz. The ball made contact with a soft pad surface here.",
        "audio_data_type": "thud",
        "visual_desc": "📈 Trajectory vectors calculated! The ball pitched in line, struck in line, and was 98.4% projected to crash straight into the middle stump.",
        "time_desc": "⏱️ Synced up! Pad contact and visual impact match within a perfect 1.2ms window.",
        "capture_type": "trajectory"
    },
    "clean_beat": {
        "id": "clean_beat",
        "title": "Scenario C: Clean Beat (Not Out)",
        "decision": "NOT OUT",
        "banner_msg": "🎉 NOT OUT - EXCELLENT REVIEW!",
        "chat_msg": "Fantastic review! The ball beat the bat cleanly with a massive gap. Not Out!",
        "ocr_state": "Over 2.5 | Mitchell Starc to Rohit Sharma",
        "audio_desc": "🍃 Absolute silence on the microphones. Only standard stadium crowd ambience detected.",
        "audio_data_type": "flatline",
        "visual_desc": "📏 Safe and sound! Tracking pixels confirm a wide 14-pixel clearance gap between the ball and the bat edge.",
        "time_desc": "✖️ Zero overlap between visual coordinates and acoustic anomalies.",
        "capture_type": "clear_gap"
    }
}
