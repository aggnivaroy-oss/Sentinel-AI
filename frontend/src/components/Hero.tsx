'use client';
import { motion } from 'framer-motion';
import { Shield } from 'lucide-react';
import { useTranslations } from 'next-intl';

export default function Hero() {
  const t = useTranslations('Index');

  const scrollToScanner = () => {
    const element = document.getElementById('scanner-section');
    if (element) {
      element.scrollIntoView({ behavior: 'smooth' });
    }
  };

  const showAbout = () => {
    alert("SentinelAI 2026: AI-powered phishing detection for the modern web. Built with Next.js, FastAPI, and local ML heuristics.");
  };

  return (
    <section className="relative pt-20 pb-12 overflow-hidden">
      <div className="container mx-auto px-6 relative z-10">
        <motion.div 
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8 }}
          className="text-center"
        >
          <div className="flex justify-center mb-6">
            <div className="p-3 rounded-full glass neon-border">
              <Shield className="w-12 h-12 neon-text-blue" />
            </div>
          </div>
          <h1 className="text-5xl md:text-7xl font-bold mb-6 bg-clip-text text-transparent bg-gradient-to-r from-cyan-400 to-purple-500">
            {t('hero_title')}
          </h1>
          <p className="text-xl text-gray-400 mb-10 max-w-2xl mx-auto">
            {t('hero_subtitle')}
          </p>
          <div className="flex flex-col sm:flex-row justify-center gap-4">
            <button 
              onClick={scrollToScanner}
              className="px-8 py-4 rounded-full bg-cyan-500 hover:bg-cyan-400 text-black font-bold transition-all transform hover:scale-105 shadow-[0_0_20px_rgba(6,182,212,0.5)] active:scale-95"
            >
              {t('scan_now')}
            </button>
            <button 
              onClick={showAbout}
              className="px-8 py-4 rounded-full glass border border-white/10 hover:border-cyan-500/50 transition-all active:scale-95"
            >
              {t('learn_more')}
            </button>
          </div>
        </motion.div>
      </div>
      
      <div className="absolute top-0 left-1/2 -translate-x-1/2 w-full h-full cyber-grid -z-10 opacity-30"></div>
    </section>
  );
}
