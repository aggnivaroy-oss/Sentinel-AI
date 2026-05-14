import Hero from '@/components/Hero';
import Scanner from '@/components/Scanner';
import SMSAnalyzer from '@/components/SMSAnalyzer';
import QRScanner from '@/components/QRScanner';
import AccessibilityToggle from '@/components/AccessibilityToggle';

export default function IndexPage() {
  return (
    <main className="min-h-screen pb-24">
      <AccessibilityToggle />
      <Hero />
      
      <div id="scanner-section" className="container mx-auto px-6 py-12">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          <div className="space-y-8">
            <h2 className="text-3xl font-bold neon-text-blue">
              Web & Banking Security
            </h2>
            <Scanner />
            <QRScanner />
          </div>
          <div className="space-y-8">
            <h2 className="text-3xl font-bold text-neon-purple">
              Message Risk Analysis
            </h2>
            <SMSAnalyzer />
            
            {/* AI Explanation Feature Card */}
            <div className="glass p-8 border border-cyan-500/20">
              <h3 className="text-xl font-bold mb-4 text-cyan-400">🛡️ AI Sentinel Protection</h3>
              <p className="text-sm text-gray-400 mb-4">
                Our AI engine analyzes millions of data points to explain threats in simple language. 
                Whether it's a fake SBI banking page or a scam SMS, SentinelAI has you covered.
              </p>
              <div className="flex gap-2">
                <span className="px-3 py-1 bg-cyan-500/10 rounded-full text-xs text-cyan-500">Multilingual Voice</span>
                <span className="px-3 py-1 bg-purple-500/10 rounded-full text-xs text-purple-500">Heuristic Engine</span>
              </div>
            </div>
          </div>
        </div>
      </div>
      
      {/* Footer */}
      <footer className="py-12 border-t border-white/5 text-center text-gray-500">
        <p>© 2026 🛡️ SentinelAI - Codorra Hackathon</p>
      </footer>
    </main>
  );
}
