// SentinelAI Shield - Page Blocker Content Script

chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
    if (request.action === 'BLOCK_PAGE') {
        injectBlockerOverlay(request.reason, request.score);
    }
});

function injectBlockerOverlay(reason, score) {
    // Remove existing content to "block" the site
    document.documentElement.innerHTML = '';
    
    const overlay = document.createElement('div');
    overlay.style.cssText = `
        position: fixed;
        top: 0;
        left: 0;
        width: 100vw;
        height: 100vh;
        background: linear-gradient(135deg, #0f0000 0%, #3a0000 100%);
        color: white;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        z-index: 999999999;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        text-align: center;
        padding: 20px;
    `;

    overlay.innerHTML = `
        <div style="background: rgba(255,255,255,0.05); padding: 40px; border-radius: 20px; border: 1px solid #ff4444; box-shadow: 0 0 50px rgba(255,0,0,0.3); max-width: 600px;">
            <div style="font-size: 80px; margin-bottom: 20px;">🛡️</div>
            <h1 style="color: #ff4444; font-size: 32px; margin-bottom: 10px;">DANGER: PHISHING DETECTED</h1>
            <p style="font-size: 18px; color: #ff9999; margin-bottom: 20px;">SentinelAI Shield has blocked this page to protect your credentials.</p>
            
            <div style="background: rgba(0,0,0,0.3); padding: 20px; border-radius: 10px; margin-bottom: 30px; text-align: left;">
                <strong style="color: #00f2ff;">AI Analysis:</strong>
                <p style="color: #cccccc; margin-top: 10px; font-style: italic;">"${reason}"</p>
                <div style="margin-top: 15px; font-size: 14px; color: #888;">Risk Score: <span style="color: #ff4444;">${score}/100</span></div>
            </div>

            <button id="goBackBtn" style="background: #ff4444; color: white; border: none; padding: 15px 40px; font-size: 18px; font-weight: bold; border-radius: 50px; cursor: pointer; transition: 0.3s; box-shadow: 0 0 20px rgba(255,68,68,0.4);">
                Get Me Out of Here
            </button>
            <p style="margin-top: 20px; font-size: 12px; color: #666; cursor: pointer; text-decoration: underline;" id="proceedAnyway">Proceed anyway (Not Recommended)</p>
        </div>
    `;

    document.body.appendChild(overlay);

    document.getElementById('goBackBtn').onclick = () => {
        window.history.back();
    };

    document.getElementById('proceedAnyway').onclick = () => {
        if (confirm("Are you sure? This site is highly likely to be a SCAM.")) {
            location.reload(); // Note: This might cause it to be blocked again immediately
        }
    };
    
    // Voice Warning
    const msg = new SpeechSynthesisUtterance("Warning! SentinelAI has detected and blocked a possible phishing attempt.");
    window.speechSynthesis.speak(msg);
}
