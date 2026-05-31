'use client';

import { useState } from 'react';

import { motion, AnimatePresence } from 'framer-motion';

import {
  Search,
  Loader2,
  AlertTriangle,
  CheckCircle,
  Bot
} from 'lucide-react';

import axios from 'axios';

export default function Scanner() {

  // =========================
  // STATES
  // =========================

  const [url, setUrl] = useState('');

  const [isScanning, setIsScanning] = useState(false);

  const [result, setResult] = useState<any>(null);

  // =========================
  // SCAN FUNCTION
  // =========================

  const handleScan = async () => {

    if (!url) return;

    setIsScanning(true);

    setResult(null);

    try {

      // =========================
      // SEND TO FASTAPI BACKEND
      // =========================

      const response = await axios.post(

        'http://127.0.0.1:8000/scan-url',

        {
          url: url
        },

        {
          timeout: 10000
        }
      );

      // =========================
      // SAVE RESPONSE
      // =========================

      setResult(response.data);

      // =========================
      // VOICE WARNING
      // =========================

      if (response.data.status === 'danger') {

        const msg = new SpeechSynthesisUtterance(

          'Warning! SentinelAI detected a phishing website.'
        );

        window.speechSynthesis.speak(msg);
      }

    } catch (error) {

      console.error("Backend connection failed:", error);

      // =========================
      // SHOW ERROR
      // =========================

      setResult({

        status: "error",

        risk_score: 0,

        reasons: [
          "Backend connection failed"
        ],

        ai_explanation:
          "SentinelAI backend is offline or unreachable."
      });

    } finally {

      setIsScanning(false);
    }
  };

  return (

    <div className="glass p-8 relative overflow-hidden">

      {/* =========================
          SCANNING EFFECT
      ========================= */}

      {isScanning && (
        <div className="scanner-line"></div>
      )}

      {/* =========================
          INPUT SECTION
      ========================= */}

      <div className="flex flex-col md:flex-row gap-4 mb-8">

        <div className="relative flex-1">

          <Search className="absolute left-4 top-1/2 -translate-y-1/2 text-gray-500" />

          <input
            type="text"
            placeholder="Enter URL"
            className="w-full bg-white/5 border border-white/10 rounded-xl py-4 pl-12 pr-4 focus:outline-none focus:border-cyan-500 transition-all text-white"
            value={url}
            onChange={(e) => setUrl(e.target.value)}
          />

        </div>

        <button
          onClick={handleScan}
          disabled={isScanning}
          className="px-8 py-4 rounded-xl bg-cyan-500 text-black font-bold disabled:opacity-50 flex items-center justify-center gap-2 hover:bg-cyan-400"
        >

          {isScanning ? (
            <Loader2 className="animate-spin" />
          ) : null}

          Analyze

        </button>

      </div>

      {/* =========================
          RESULTS
      ========================= */}

      <AnimatePresence>

        {result && (

          <motion.div

            initial={{
              opacity: 0,
              scale: 0.95
            }}

            animate={{
              opacity: 1,
              scale: 1
            }}

            className={`p-6 rounded-xl border ${
              result.status === 'danger'
                ? 'border-red-500/50 bg-red-500/10'
                : result.status === 'safe'
                ? 'border-emerald-500/50 bg-emerald-500/10'
                : 'border-yellow-500/50 bg-yellow-500/10'
            }`}
          >

            {/* =========================
                HEADER
            ========================= */}

            <div className="flex items-center gap-4 mb-6">

              {result.status === 'danger' ? (

                <AlertTriangle className="w-8 h-8 text-red-500" />

              ) : (

                <CheckCircle className="w-8 h-8 text-emerald-500" />

              )}

              <div>

                <h3 className="text-xl font-bold">

                  {result.status === 'danger'
                    ? 'DANGER'
                    : result.status === 'safe'
                    ? 'SAFE'
                    : 'ERROR'}

                </h3>

                <p className="text-gray-400">

                  Risk Score:
                  {' '}
                  {result.risk_score}/100

                </p>

              </div>

            </div>

            {/* =========================
                AI EXPLANATION
            ========================= */}

            <div className="bg-black/20 p-4 rounded-lg mb-4 border border-white/5">

              <div className="flex items-center gap-2 mb-2 text-cyan-400">

                <Bot className="w-4 h-4" />

                <span className="text-xs font-bold uppercase tracking-wider">

                  SentinelAI Explanation

                </span>

              </div>

              <p className="text-sm text-gray-300 italic">

                "{result.ai_explanation}"

              </p>

            </div>

            {/* =========================
                REASONS
            ========================= */}

            <ul className="space-y-2">

              {result.reasons?.map(

                (reason: string, i: number) => (

                  <li
                    key={i}
                    className="flex items-start gap-2 text-sm text-gray-400"
                  >

                    <div className="w-1.5 h-1.5 rounded-full bg-cyan-500 mt-1.5 shrink-0" />

                    {reason}

                  </li>
                )
              )}

            </ul>

          </motion.div>
        )}

      </AnimatePresence>

    </div>
  );
}