'use client';
import { useState } from 'react';
import { QrCode, Upload, Loader2, ShieldCheck, ShieldAlert } from 'lucide-react';
import jsQR from 'jsqr';
import { useTranslations } from 'next-intl';

export default function QRScanner() {
  const t = useTranslations('Scanner');
  const [isScanning, setIsScanning] = useState(false);
  const [result, setResult] = useState<any>(null);

  const handleFileUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;

    setIsScanning(true);
    setResult(null);

    const reader = new FileReader();
    reader.onload = (event) => {
      const img = new Image();
      img.onload = () => {
        const canvas = document.createElement('canvas');
        const context = canvas.getContext('2d');
        if (!context) return;

        canvas.width = img.width;
        canvas.height = img.height;
        context.drawImage(img, 0, 0);

        const imageData = context.getImageData(0, 0, canvas.width, canvas.height);
        const code = jsQR(imageData.data, imageData.width, imageData.height);

        if (code) {
          analyzeQRUrl(code.data);
        } else {
          setResult({ status: 'error', message: 'No QR code found in this image.' });
          setIsScanning(false);
        }
      };
      img.src = event.target?.result as string;
    };
    reader.readAsDataURL(file);
  };

  const analyzeQRUrl = (url: string) => {
    // Simulation of safety check for QR extracted URL
    const isMalicious = url.includes('malware') || url.includes('phish') || url.includes('bit.ly');
    
    setResult({
      status: isMalicious ? 'danger' : 'safe',
      url: url,
      explanation: isMalicious 
        ? "This QR code points to a suspicious shortened or known malicious link."
        : "The QR code link appears safe and direct."
    });
    setIsScanning(false);

    if (isMalicious) {
      const msg = new SpeechSynthesisUtterance(t('voice_warning'));
      window.speechSynthesis.speak(msg);
    }
  };

  return (
    <div className="glass p-8 mt-12 relative overflow-hidden">
      <h3 className="text-2xl font-bold mb-6 flex items-center gap-2">
        <QrCode className="text-cyan-400" />
        QR Code Threat Scanner
      </h3>
      
      <div className="border-2 border-dashed border-white/10 rounded-xl p-10 text-center hover:border-cyan-500/50 transition-all cursor-pointer relative">
        <input 
          type="file" 
          accept="image/*" 
          className="absolute inset-0 opacity-0 cursor-pointer" 
          onChange={handleFileUpload}
        />
        {isScanning ? (
          <Loader2 className="w-12 h-12 mx-auto animate-spin text-cyan-400" />
        ) : (
          <Upload className="w-12 h-12 mx-auto text-gray-500 mb-4" />
        )}
        <p className="text-gray-400">Upload QR Image to Scan for Malicious Links</p>
      </div>

      {result && (
        <div className={`mt-6 p-4 rounded-xl border ${result.status === 'danger' ? 'border-red-500/50 bg-red-500/10' : 'border-emerald-500/50 bg-emerald-500/10'}`}>
          <div className="flex items-center gap-3 mb-2">
            {result.status === 'danger' ? <ShieldAlert className="text-red-500" /> : <ShieldCheck className="text-emerald-500" />}
            <span className="font-bold">{result.status === 'danger' ? 'Malicious QR Detected' : 'QR Link Safe'}</span>
          </div>
          <p className="text-xs text-gray-500 mb-2 truncate">{result.url}</p>
          <p className="text-sm text-gray-400">{result.explanation}</p>
        </div>
      )}
    </div>
  );
}
