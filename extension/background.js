// SentinelAI Shield - Background Protection Service
const BACKEND_URL = 'http://localhost:8000/api/v1/analyze/url';

chrome.tabs.onUpdated.addListener(async (tabId, changeInfo, tab) => {
    if (changeInfo.status === 'loading' && tab.url && tab.url.startsWith('http')) {
        console.log(`🛡️ SentinelAI: Checking safety of ${tab.url}`);
        
        try {
            const response = await fetch(BACKEND_URL, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ url: tab.url })
            });
            
            const data = await response.json();
            
            if (data.status === 'danger') {
                console.warn(`🚨 DANGER DETECTED: ${tab.url}`);
                // Notify the content script to block the page
                chrome.tabs.sendMessage(tabId, {
                    action: 'BLOCK_PAGE',
                    reason: data.ai_explanation,
                    score: data.risk_score
                });
                
                // Show a system notification
                chrome.notifications.create({
                    type: 'basic',
                    title: '🛡️ SentinelAI: Phishing Blocked!',
                    message: `Blocked suspicious site: ${tab.url}`,
                    priority: 2
                });
            }
        } catch (error) {
            console.error('🛡️ SentinelAI: Backend unreachable', error);
        }
    }
});
