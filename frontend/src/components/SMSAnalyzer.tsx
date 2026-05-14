'use client';
import { useState } from 'react';
import { motion } from 'framer-motion';
import { MessageSquare, AlertCircle, CheckCircle, ShieldAlert } from 'lucide-react';
import { useTranslations } from 'next-intl';

export default function SMSAnalyzer() {
  const t = useTranslations('Scanner');
  const [text, setText] = useState('');
  const [result, setResult] = useState<any>(null);

  const analyzeSMS = () => {
    if (!text) return;
    
    // Local heuristic logic for SMS scams
    const scamKeywords = ['win', 'lottery', 'reward', 'otp', 'urgent', 'blocked', 'verify', 'click here', 'limited time'];
    const lowerText = text.toLowerCase();
    const foundKeywords = scamKeywords.filter(kw => lowerText.includes(kw));
    
    const isScam = foundKeywords.length >= 2 || lowerText.includes('otp');
    
    setResult({
      status: isScam ? 'danger' : 'safe',
      score: isScam ? 92 : 5,
      explanation: isScam 
        ? "This message uses urgency and requests sensitive info (OTP/Verification), common in banking scams."
        : "No typical scam patterns detected in this message."
    });

    if (isScam) {
      const msg = new SpeechSynthesisUtterance(t('voice_warning'));
      window.speechSynthesis.speak(msg);
    }
  };

  return (
    <div className="glass p-8 mt-12">
      <h3 className="text-2xl font-bold mb-6 flex items-center gap-2">
        <MessageSquare className="text-neon-purple" />
        Scam SMS/Email Analyzer
      </h3>
      <textarea 
        className="w-full h-32 bg-white/5 border border-white/10 rounded-xl p-4 mb-4 focus:border-neon-purple outline-none transition-all"
        placeholder="Paste the suspicious SMS or Email text here..."
        value={text}
        onChange={(e) => setText(e.target.value)}
      />
      <button 
        onClick={analyzeSMS}
        className="w-full py-4 rounded-xl bg-purple-600 hover:bg-purple-500 font-bold transition-all"
      >
        Analyze Message
      </button>

      {result && (
        <motion.div 
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          className={`mt-6 p-4 rounded-xl border ${result.status === 'danger' ? 'border-red-500/50 bg-red-500/10' : 'border-emerald-500/50 bg-emerald-500/10'}`}
        >
          <div className="flex items-center gap-3 mb-2">
            {result.status === 'danger' ? <ShieldAlert className="text-red-500" /> : <CheckCircle className="text-emerald-500" />}
            <span className="font-bold">{result.status === 'danger' ? 'Potential Scam Detected' : 'Likely Safe'}</span>
          </div>
          <p className="text-sm text-gray-400">{result.explanation}</p>
        </motion.div>
      )}
    </div>
  );
}
