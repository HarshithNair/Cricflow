// CricFlow Client Application State
let activeScenarioData = null;
let liveScoreIntervalId = null;
let currentTab = 'home';
let transitionTriggered = false;

// Helper to get the correct API URL (resolves to local backend if running static frontend elsewhere)
function getApiUrl(path) {
    const isLocalHost = window.location.origin.includes("localhost") || window.location.origin.includes("127.0.0.1");
    // If not running locally on port 8000, fall back to targeting localhost:8000
    return isLocalHost ? path : `http://localhost:8000${path}`;
}

// Initialize on page load
document.addEventListener("DOMContentLoaded", () => {
    setupScrollTrigger();
    setupTabNavigation();
    setupIngestHandlers();
    startScoreboardPolling();
    initializeStadiumScan();
    checkPaymentSuccess();
});

// Check for redirection from successful payments
function checkPaymentSuccess() {
    const urlParams = new URLSearchParams(window.location.search);
    if (urlParams.get("payment") === "success") {
        const planName = urlParams.get("plan") || "Pro";
        // Auto-run the transition into the cockpit
        setTimeout(() => {
            triggerWicketBurstTransition();
            setTimeout(() => {
                showToast(`⚡ Subscription Active: Welcome to CricFlow ${planName.toUpperCase()}!`);
            }, 2000);
        }, 600);
    }
}

// 1. SCROLL REVEAL SPLASH SCREEN TRANSITION
function setupScrollTrigger() {
    const scrollTrigger = document.getElementById("scroll-trigger");
    
    // Trigger on click
    scrollTrigger.addEventListener("click", () => {
        triggerWicketBurstTransition();
    });

    // Trigger on scroll past 30px (reduced threshold for quicker response)
    window.addEventListener("scroll", () => {
        if (window.scrollY > 30 && !transitionTriggered) {
            triggerWicketBurstTransition();
        }
    });

    // Mouse wheel event detection (works even if page is lock-viewported without scrollbar)
    window.addEventListener("wheel", (e) => {
        if (e.deltaY > 30 && !transitionTriggered) {
            triggerWicketBurstTransition();
        }
    }, { passive: true });

    // Touch swipe gesture support for mobile/touch screens
    let touchStartY = 0;
    window.addEventListener("touchstart", (e) => {
        touchStartY = e.touches[0].clientY;
    }, { passive: true });

    window.addEventListener("touchmove", (e) => {
        const touchEndY = e.touches[0].clientY;
        const diffY = touchStartY - touchEndY; // swipe up
        if (diffY > 40 && !transitionTriggered) {
            triggerWicketBurstTransition();
        }
    }, { passive: true });
}

function triggerWicketBurstTransition() {
    if (transitionTriggered) return;
    transitionTriggered = true;

    // Lock scrolling on body
    document.body.style.overflow = "hidden";

    // Select animated elements
    const overlay = document.getElementById("wicket-burst-overlay");
    const ball = document.getElementById("anim-ball");
    const bailL = document.getElementById("bail-l");
    const bailR = document.getElementById("bail-r");
    const stumpL = document.getElementById("stump-l");
    const stumpM = document.getElementById("stump-m");
    const stumpR = document.getElementById("stump-r");
    const burstText = document.getElementById("burst-text");
    const flash = document.getElementById("flash-overlay");
    const splash = document.getElementById("splash-screen");
    const cockpit = document.getElementById("dashboard-cockpit");

    // Reveal overlay
    overlay.classList.remove("opacity-0", "pointer-events-none");
    overlay.classList.add("opacity-100", "pointer-events-auto");

    // Start ball sweep across stumps
    setTimeout(() => {
        ball.classList.add("ball-action");
    }, 100);

    // Strike Stumps (collision timing at 800ms)
    setTimeout(() => {
        // Send bails flying
        bailL.classList.add("left-bail-action");
        bailR.classList.add("right-bail-action");
        
        // Shake stumps
        stumpL.classList.add("stump-action");
        stumpM.classList.add("stump-action");
        stumpR.classList.add("stump-action");
        
        // Show status text
        burstText.classList.remove("opacity-0");
        burstText.classList.add("opacity-100");
    }, 900);

    // Trigger Camera Flash Overlay (at 1500ms)
    setTimeout(() => {
        flash.classList.add("flash-action");
    }, 1500);

    // Complete transition (at 1800ms)
    setTimeout(() => {
        // Swap screens
        splash.classList.add("hidden");
        cockpit.classList.remove("hidden");
        
        // Reset window scroll coordinate
        window.scrollTo(0, 0);
        document.body.style.overflow = "auto";
        document.body.classList.remove("min-h-[115vh]");
        
        // Fade out transition overlay
        overlay.classList.remove("opacity-100", "pointer-events-auto");
        overlay.classList.add("opacity-0", "pointer-events-none");
        
        showToast("🚀 Connected to Live Match Officiating Dashboard!");
    }, 1900);
}

// 2. STADIUM COCKPIT ROUTER & TAB SWITCHING
function setupTabNavigation() {
    const tabs = document.querySelectorAll(".nav-tab");
    tabs.forEach(tab => {
        tab.addEventListener("click", () => {
            const targetTab = tab.getAttribute("data-tab");
            switchToTab(targetTab);
        });
    });
}

function switchToTab(tabId) {
    currentTab = tabId;
    
    // Update active tab button classes
    const tabs = document.querySelectorAll(".nav-tab");
    tabs.forEach(tab => {
        const tId = tab.getAttribute("data-tab");
        if (tId === tabId) {
            tab.className = "nav-tab transition-all duration-200 px-6 py-2.5 rounded-xl font-black text-xs tracking-wider font-barlow uppercase bg-brandBlue text-white shadow-md";
        } else {
            tab.className = "nav-tab transition-all duration-200 px-6 py-2.5 rounded-xl font-black text-xs tracking-wider font-barlow uppercase text-brandBlue hover:bg-gray-50 border border-transparent";
        }
    });

    // Toggle view visibility
    const views = document.querySelectorAll(".tab-view");
    views.forEach(view => {
        if (view.id === `view-${tabId}`) {
            view.classList.remove("hidden");
        } else {
            view.classList.add("hidden");
        }
    });
}

// 3. BROADCAST SCOREBOARD TICKER POLLING
function startScoreboardPolling() {
    const pollScore = () => {
        fetch(getApiUrl("/api/live-score"))
            .then(res => res.json())
            .then(data => {
                document.getElementById("live-score-str").innerText = data.score_str;
                document.getElementById("live-striker").innerText = data.batsman;
                document.getElementById("live-nonstriker").innerText = data.non_striker;
                document.getElementById("live-bowler").innerText = data.bowler;
            })
            .catch(err => console.error("Score polling error:", err));
    };

    // Poll immediately on load, then every 3 seconds
    pollScore();
    liveScoreIntervalId = setInterval(pollScore, 3000);
}

// Initialize stadium map with live radar SVG from backend
function initializeStadiumScan() {
    fetch(getApiUrl("/api/analyze"), {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ scenario_id: "caught_behind" })
    })
    .then(res => res.json())
    .then(data => {
        if (data.svg_stadium) {
            document.getElementById("stadium-svg-container").innerHTML = data.svg_stadium;
        }
    })
    .catch(err => console.error("Stadium scan setup error:", err));
}

// 4. INGEST CONTROLLERS & DRAG-AND-DROP PIPELINE
let selectedFile = null;

function setupIngestHandlers() {
    const dropzone = document.getElementById("dropzone");
    const mediaUpload = document.getElementById("media-upload");
    const youtubeInput = document.getElementById("youtube-url");
    const youtubeBtn = document.getElementById("youtube-ingest-btn");
    const runAnalysisBtn = document.getElementById("run-analysis-btn");
    const analyzeLastBallBtn = document.getElementById("analyze-last-ball-btn");

    // Drag-over styling
    dropzone.addEventListener("dragover", (e) => {
        e.preventDefault();
        dropzone.classList.add("border-brandBlue", "bg-emerald-50/20");
    });

    dropzone.addEventListener("dragleave", () => {
        dropzone.classList.remove("border-brandBlue", "bg-emerald-50/20");
    });

    dropzone.addEventListener("drop", (e) => {
        e.preventDefault();
        dropzone.classList.remove("border-brandBlue", "bg-emerald-50/20");
        if (e.dataTransfer.files.length > 0) {
            handleFileSelect(e.dataTransfer.files[0]);
        }
    });

    mediaUpload.addEventListener("change", (e) => {
        if (e.target.files.length > 0) {
            handleFileSelect(e.target.files[0]);
        }
    });

    // YouTube URL Ingest
    youtubeBtn.addEventListener("click", () => {
        const url = youtubeInput.value.trim();
        if (url) {
            showToast("🔗 YouTube Live stream feed link ingested successfully!");
            youtubeInput.value = "";
        } else {
            showToast("⚠️ Please enter a valid YouTube URL stream link.");
        }
    });

    // Run Analysis Button Trigger
    runAnalysisBtn.addEventListener("click", () => {
        // Choose active scenario: if file uploaded, try matching it, else default/random
        let reqBody = {};
        if (selectedFile) {
            reqBody.file_name = selectedFile.name;
        }
        
        triggerDigitFlipOverlay(reqBody);
    });

    // Analyze Last Ball Header CTA
    analyzeLastBallBtn.addEventListener("click", () => {
        triggerDigitFlipOverlay({});
    });
}

function handleFileSelect(file) {
    selectedFile = file;
    const status = document.getElementById("upload-status");
    const mainText = document.getElementById("upload-main-text");
    const subText = document.getElementById("upload-sub-text");
    
    mainText.innerText = "Match Clip Selected";
    subText.innerText = `File: ${file.name} (${(file.size / (1024 * 1024)).toFixed(2)} MB)`;
    status.innerText = "✓ File loaded. Click Run CricFlow Analysis below.";
    status.classList.remove("hidden");
    showToast(`📁 Raw video file "${file.name}" loaded successfully.`);
}

// 5. SPLIT DIGIT FLIP RESOLVER SIMULATION
function triggerDigitFlipOverlay(reqBody) {
    const overlay = document.getElementById("digit-flip-overlay");
    const digit1 = document.getElementById("digit-1");
    const digit2 = document.getElementById("digit-2");
    const statusText = document.getElementById("digit-status-text");

    // Reset digits
    digit1.innerText = "0";
    digit2.innerText = "0";
    statusText.innerText = "Scanning scoreboard OCR data...";

    // Show overlay
    overlay.classList.remove("opacity-0", "pointer-events-none");
    overlay.classList.add("opacity-100", "pointer-events-auto");

    // Interval to count up percentage
    let currentPercent = 0;
    const progressInterval = setInterval(() => {
        currentPercent += 5;
        if (currentPercent >= 100) {
            currentPercent = 99; // Cap at 99 during loading
        }
        
        const d1 = Math.floor(currentPercent / 10);
        const d2 = currentPercent % 10;
        
        digit1.innerText = d1;
        digit2.innerText = d2;

        // Apply flip class for anim feedback
        digit1.classList.add("digit-flip");
        digit2.classList.add("digit-flip");
        setTimeout(() => {
            digit1.classList.remove("digit-flip");
            digit2.classList.remove("digit-flip");
        }, 300);

        // Update status text milestones
        if (currentPercent === 25) {
            statusText.innerText = "Syncing stump mic spectrogram waves...";
        } else if (currentPercent === 55) {
            statusText.innerText = "Interpolating Hawkeye trajectory paths...";
        } else if (currentPercent === 85) {
            statusText.innerText = "Resolving broadcast decision lock frame...";
        }
    }, 100);

    // Call API analyze endpoint after 2 seconds
    setTimeout(() => {
        clearInterval(progressInterval);
        
        fetch(getApiUrl("/api/analyze"), {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(reqBody)
        })
        .then(res => res.json())
        .then(data => {
            // Resolve digits to 100% (represented by 0 0 or similar, let's set 9 9)
            digit1.innerText = "9";
            digit2.innerText = "9";
            
            // Hide digit flip overlay
            overlay.classList.remove("opacity-100", "pointer-events-auto");
            overlay.classList.add("opacity-0", "pointer-events-none");
            
            // Hydrate dashboard
            hydrateAnalysisSuite(data);
            
            // Route to Analysis Suite View
            switchToTab("analysis");
            showToast(`✅ Decision Pipeline Resolved: ${data.decision}!`);
        })
        .catch(err => {
            console.error("Analysis pipeline error:", err);
            overlay.classList.remove("opacity-100", "pointer-events-auto");
            overlay.classList.add("opacity-0", "pointer-events-none");
            showToast("❌ Analysis pipeline error. Please try again.");
        });
    }, 2000);
}

// 6. DASHBOARD DATA HYDRATION
function hydrateAnalysisSuite(data) {
    activeScenarioData = data;
    
    // Verdict banner setup
    const banner = document.getElementById("verdict-banner");
    const decisionText = document.getElementById("verdict-decision-text");
    const detailText = document.getElementById("verdict-detail-text");
    
    decisionText.innerText = data.decision;
    detailText.innerText = data.banner_msg || `${data.decision} CONFIRMED`;
    
    // Reset animations
    decisionText.classList.remove("animate-verdict-out", "animate-verdict-notout");
    void decisionText.offsetWidth; // Force reflow to restart animation
    
    if (data.decision === "OUT") {
        banner.className = "bg-brandRed text-white rounded-2xl p-6 shadow-lg flex flex-col items-center justify-center relative overflow-hidden transition-all duration-500 min-h-[240px] glow-red border border-red-500/20";
        decisionText.className = "text-5xl md:text-7xl lg:text-9xl font-black font-barlow tracking-widest leading-none text-white select-none uppercase drop-shadow-md animate-verdict-out";
    } else {
        banner.className = "bg-brandGreen text-brandBlue rounded-2xl p-6 shadow-lg flex flex-col items-center justify-center relative overflow-hidden transition-all duration-500 min-h-[240px] glow-green border border-emerald-400/20";
        decisionText.className = "text-5xl md:text-7xl lg:text-9xl font-black font-barlow tracking-widest leading-none text-brandBlue select-none uppercase drop-shadow-md animate-verdict-notout";
    }

    // Detail Cards Hydration
    document.getElementById("ocr-desc").innerText = data.ocr_state;
    document.getElementById("audio-desc").innerText = data.audio_desc;
    document.getElementById("visual-desc").innerText = data.visual_desc;
    document.getElementById("time-desc").innerText = data.time_desc;

    // SVG graphics injections
    document.getElementById("acoustic-wave-container").innerHTML = data.svg_waveform || "";
    document.getElementById("geometric-path-container").innerHTML = data.svg_trajectory || "";
    document.getElementById("moment-frame-container").innerHTML = data.svg_moment_frame || "";

    // Hydrate Reports Table
    const tableBody = document.getElementById("audit-table-body");
    tableBody.innerHTML = `
        <tr class="hover:bg-gray-50/50 transition-colors duration-150">
            <td class="p-4 font-black">Scenario ID</td>
            <td class="p-4 text-gray-500 font-semibold">Active calibration scenario unique ID</td>
            <td class="p-4"><span class="bg-brandBlue/10 text-brandBlue px-2 py-0.5 rounded font-bold uppercase">${data.id}</span></td>
        </tr>
        <tr class="hover:bg-gray-50/50 transition-colors duration-150">
            <td class="p-4 font-black">OCR Match Context</td>
            <td class="p-4 text-gray-500 font-semibold">Parsed active teams, batsmen, bowlers and overs</td>
            <td class="p-4 font-extrabold text-brandBlue">${data.ocr_state}</td>
        </tr>
        <tr class="hover:bg-gray-50/50 transition-colors duration-150">
            <td class="p-4 font-black">Acoustic Audio Peaks</td>
            <td class="p-4 text-gray-500 font-semibold">Stump mic sound wave calibration values</td>
            <td class="p-4 font-semibold text-gray-600">${data.audio_desc}</td>
        </tr>
        <tr class="hover:bg-gray-50/50 transition-colors duration-150">
            <td class="p-4 font-black">Geometric Trajectories</td>
            <td class="p-4 text-gray-500 font-semibold">Hawkeye pixel clearances and pitching tracking lines</td>
            <td class="p-4 font-semibold text-gray-600">${data.visual_desc}</td>
        </tr>
        <tr class="hover:bg-gray-50/50 transition-colors duration-150">
            <td class="p-4 font-black">Official Decision Verdict</td>
            <td class="p-4 text-gray-500 font-semibold">Final validated match referee decision outputs</td>
            <td class="p-4"><span class="${data.decision === "OUT" ? "bg-brandRed text-white" : "bg-brandGreen text-brandBlue"} px-3 py-1 rounded-lg font-black text-xs font-barlow tracking-wider">${data.decision}</span></td>
        </tr>
        <tr class="hover:bg-gray-50/50 transition-colors duration-150">
            <td class="p-4 font-black">Referee Docket Comments</td>
            <td class="p-4 text-gray-500 font-semibold">Final referee logging instructions</td>
            <td class="p-4 font-semibold text-gray-600">${data.chat_msg}</td>
        </tr>
    `;

    // Hook up Report Downloads
    setupReportDownloads(data);
}

// 7. REPORT EXPORTS (PDF / DOCX STREAMS)
function setupReportDownloads(data) {
    const pdfBtn = document.getElementById("download-pdf-btn");
    const docxBtn = document.getElementById("download-docx-btn");

    // Reset listeners by cloning buttons
    const newPdfBtn = pdfBtn.cloneNode(true);
    const newDocxBtn = docxBtn.cloneNode(true);
    pdfBtn.parentNode.replaceChild(newPdfBtn, pdfBtn);
    docxBtn.parentNode.replaceChild(newDocxBtn, docxBtn);

    // PDF download fetch
    newPdfBtn.addEventListener("click", () => {
        showToast("⏳ Compiling official PDF report...");
        fetch(getApiUrl("/api/generate-report"), {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(data)
        })
        .then(res => {
            if (!res.ok) throw new Error("PDF build failed on server.");
            return res.blob();
        })
        .then(blob => {
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement("a");
            a.href = url;
            a.download = `CricFlow_AI_Report_${data.id}.pdf`;
            document.body.appendChild(a);
            a.click();
            a.remove();
            window.URL.revokeObjectURL(url);
            showToast("🎉 Official PDF report downloaded successfully!");
        })
        .catch(err => {
            console.error("PDF download error:", err);
            showToast("❌ PDF generation failed. Ensure backend has ReportLab installed.");
        });
    });

    // DOCX download mockup
    newDocxBtn.addEventListener("click", () => {
        showToast("⏳ Compiling DOCX document...");
        
        // Generate plain text file as a mock DOCX stream
        const textContent = `
CRICFLOW AI Match Officiating REPORT
=====================================
Scenario ID: ${data.id}
Verdict: ${data.decision}
Match Context: ${data.ocr_state}
Acoustic Report: ${data.audio_desc}
Geometric Report: ${data.visual_desc}
Temporal Alignment: ${data.time_desc}
Comments: ${data.chat_msg}
        `;
        const blob = new Blob([textContent], { type: "application/vnd.openxmlformats-officedocument.wordprocessingml.document" });
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url;
        a.download = `CricFlow_AI_Report_${data.id}.docx`;
        document.body.appendChild(a);
        a.click();
        a.remove();
        window.URL.revokeObjectURL(url);
        showToast("🎉 Mock DOCX report compiled & downloaded (Pro Demo)!");
    });
}

// 8. TOAST NOTIFICATION SYSTEM
function showToast(msg) {
    const toast = document.getElementById("toast-msg");
    toast.innerText = msg;
    toast.className = "fixed bottom-6 right-6 bg-brandBlue border border-gray-700 text-white px-5 py-3 rounded-xl shadow-2xl text-xs font-bold z-[100] transform translate-y-0 opacity-100 transition-all duration-300";
    
    // Reset toast position after 4.5 seconds
    setTimeout(() => {
        toast.className = "fixed bottom-6 right-6 bg-brandBlue border border-gray-700 text-white px-5 py-3 rounded-xl shadow-2xl text-xs font-bold z-[100] transform translate-y-24 opacity-0 transition-all duration-300";
    }, 4500);
}
