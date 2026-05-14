'use client';
import { useState } from 'react';
import { Accessibility, Eye, Volume2, Type } from 'lucide-react';

export default function AccessibilityToggle() {
  const [isAccessible, setIsAccessible] = useState(false);

  const toggleAccessibility = () => {
    setIsAccessible(!isAccessible);
    if (!isAccessible) {
      document.documentElement.classList.add('accessibility-mode');
    } else {
      document.documentElement.classList.add('accessibility-mode');
    }
    // Simple toggle logic for demo
    document.body.style.fontSize = !isAccessible ? '1.25rem' : '1rem';
    document.body.style.filter = !isAccessible ? 'contrast(1.2)' : 'none';
  };

  return (
    <div className="fixed bottom-6 left-6 z-50">
      <button 
        onClick={toggleAccessibility}
        className={`p-4 rounded-full shadow-xl flex items-center gap-2 transition-all ${isAccessible ? 'bg-yellow-400 text-black' : 'glass border border-white/20'}`}
      >
        <Accessibility className="w-6 h-6" />
        <span className="font-bold">{isAccessible ? 'Standard Mode' : 'Elderly Support Mode'}</span>
      </button>
    </div>
  );
}
