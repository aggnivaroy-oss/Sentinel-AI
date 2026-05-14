'use client';
import { useLocale } from 'next-intl';
import { useRouter, usePathname } from 'next/navigation';
import { Globe } from 'lucide-react';

export default function LanguageSwitcher() {
  const locale = useLocale();
  const router = useRouter();
  const pathname = usePathname();

  const handleLanguageChange = (newLocale: string) => {
    const newPath = pathname.replace(`/${locale}`, `/${newLocale}`);
    router.push(newPath);
  };

  return (
    <div className="fixed top-6 right-6 z-50 flex items-center gap-2 glass px-4 py-2 border border-white/10">
      <Globe className="w-4 h-4 text-cyan-400" />
      <select 
        value={locale}
        onChange={(e) => handleLanguageChange(e.target.value)}
        className="bg-transparent text-sm font-bold focus:outline-none cursor-pointer"
      >
        <option value="en" className="text-black">English</option>
        <option value="hi" className="text-black">हिन्दी</option>
        <option value="bn" className="text-black">বাংলা</option>
        <option value="ta" className="text-black">தமிழ்</option>
      </select>
    </div>
  );
}
