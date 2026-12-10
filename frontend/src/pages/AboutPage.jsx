import React from 'react';
import { 
  HeartHandshake, 
  HelpCircle, 
  CheckCircle2, 
  Compass, 
  ShieldAlert, 
  MessageSquareHeart, 
  BookOpen, 
  Stethoscope
} from 'lucide-react';
import { Link } from 'react-router-dom';
import { TRANSLATIONS } from '../translations';

export default function AboutPage({ currentLang }) {
  const t = TRANSLATIONS[currentLang] || TRANSLATIONS.en;
  const a = t.about;

  return (
    <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 py-10 space-y-10 text-left">
      
      {/* Page Title & Subtitle */}
      <div className="space-y-3 border-b border-[#E2ECE6] pb-8">
        <div className="inline-flex items-center gap-2 bg-[#E5F5ED] text-[#153E35] px-3.5 py-1.5 rounded-full text-xs font-bold uppercase tracking-wider">
          <HeartHandshake className="w-4 h-4 text-[#21856B]" />
          <span>Rural Health Assistant</span>
        </div>
        <h1 className="text-3xl sm:text-5xl font-extrabold text-[#153E35] tracking-tight">
          {a.title}
        </h1>
        <p className="text-base sm:text-lg text-[#536B63] max-w-3xl leading-relaxed">
          {a.subtitle}
        </p>
      </div>

      {/* Section 1: About Rural Health Assistant */}
      <section className="bg-white p-6 sm:p-8 rounded-2xl border border-[#E2ECE6] shadow-xs space-y-4">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-xl bg-[#E5F5ED] text-[#21856B] flex items-center justify-center shrink-0">
            <HeartHandshake className="w-5 h-5" />
          </div>
          <h2 className="text-xl sm:text-2xl font-bold text-[#153E35]">
            {a.aboutAppTitle}
          </h2>
        </div>
        <p className="text-sm sm:text-base text-[#20312B] leading-relaxed">
          {a.aboutAppText}
        </p>
      </section>

      {/* Section 2: Why This Application Was Created */}
      <section className="bg-white p-6 sm:p-8 rounded-2xl border border-[#E2ECE6] shadow-xs space-y-4">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-xl bg-amber-50 text-amber-700 flex items-center justify-center shrink-0">
            <HelpCircle className="w-5 h-5" />
          </div>
          <h2 className="text-xl sm:text-2xl font-bold text-[#153E35]">
            {a.whyCreatedTitle}
          </h2>
        </div>
        <p className="text-sm sm:text-base text-[#20312B] leading-relaxed">
          {a.whyCreatedText}
        </p>
      </section>

      {/* Section 3: What the Application Does */}
      <section className="bg-white p-6 sm:p-8 rounded-2xl border border-[#E2ECE6] shadow-xs space-y-5">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-xl bg-[#E5F5ED] text-[#21856B] flex items-center justify-center shrink-0">
            <CheckCircle2 className="w-5 h-5" />
          </div>
          <h2 className="text-xl sm:text-2xl font-bold text-[#153E35]">
            {a.whatAppDoesTitle}
          </h2>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 pt-2">
          {a.whatAppDoesList.map((item, idx) => {
            const parts = item.split(': ');
            const title = parts.length > 1 ? parts[0] : null;
            const desc = parts.length > 1 ? parts[1] : item;

            return (
              <div 
                key={idx} 
                className="bg-[#F8FAF8] p-4 sm:p-5 rounded-xl border border-[#E2ECE6] flex items-start gap-3.5"
              >
                <div className="w-6 h-6 rounded-full bg-[#E5F5ED] text-[#21856B] flex items-center justify-center font-bold text-xs shrink-0 mt-0.5">
                  ✓
                </div>
                <div>
                  {title && (
                    <h4 className="text-sm font-bold text-[#153E35] mb-1">
                      {title}
                    </h4>
                  )}
                  <p className="text-xs sm:text-sm text-[#536B63] leading-relaxed">
                    {desc}
                  </p>
                </div>
              </div>
            );
          })}
        </div>
      </section>

      {/* Section 4: How to Use the Application */}
      <section className="bg-gradient-to-br from-[#F0FAF5] to-[#E5F5ED]/40 p-6 sm:p-8 rounded-2xl border border-[#C4DDD2] space-y-5">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-xl bg-white text-[#21856B] flex items-center justify-center shrink-0 shadow-xs">
            <Compass className="w-5 h-5" />
          </div>
          <h2 className="text-xl sm:text-2xl font-bold text-[#153E35]">
            {a.howToUseTitle}
          </h2>
        </div>

        <ol className="space-y-3 pt-1">
          {a.howToUseSteps.map((step, idx) => (
            <li 
              key={idx} 
              className="bg-white/90 p-3.5 sm:p-4 rounded-xl border border-[#C4DDD2] flex items-start gap-3.5 text-xs sm:text-sm text-[#20312B]"
            >
              <span className="w-7 h-7 rounded-full bg-[#21856B] text-white flex items-center justify-center font-bold text-xs shrink-0 mt-0.5">
                {idx + 1}
              </span>
              <span className="leading-relaxed pt-0.5">{step}</span>
            </li>
          ))}
        </ol>

        {/* Quick action buttons */}
        <div className="flex flex-wrap gap-3 pt-3">
          <Link
            to="/assistant"
            className="inline-flex items-center gap-2 bg-[#21856B] hover:bg-[#1b6d57] text-white text-xs sm:text-sm font-bold px-4 py-2.5 rounded-xl shadow-xs transition-all"
          >
            <MessageSquareHeart className="w-4 h-4" />
            <span>Open AI Assistant</span>
          </Link>
          <Link
            to="/guidance"
            className="inline-flex items-center gap-2 bg-white hover:bg-[#E5F5ED] text-[#153E35] border border-[#C4DDD2] text-xs sm:text-sm font-bold px-4 py-2.5 rounded-xl transition-all"
          >
            <Stethoscope className="w-4 h-4 text-[#21856B]" />
            <span>Symptom Guidance</span>
          </Link>
          <Link
            to="/topics"
            className="inline-flex items-center gap-2 bg-white hover:bg-[#E5F5ED] text-[#153E35] border border-[#C4DDD2] text-xs sm:text-sm font-bold px-4 py-2.5 rounded-xl transition-all"
          >
            <BookOpen className="w-4 h-4 text-[#21856B]" />
            <span>Browse Library</span>
          </Link>
        </div>
      </section>

      {/* Section 5: Important Medical Disclaimer */}
      <section className="bg-amber-50/80 p-6 sm:p-8 rounded-2xl border border-amber-200/80 shadow-xs space-y-3">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-xl bg-amber-100 text-amber-800 flex items-center justify-center shrink-0">
            <ShieldAlert className="w-5 h-5" />
          </div>
          <h2 className="text-xl sm:text-2xl font-bold text-amber-950">
            {a.disclaimerTitle}
          </h2>
        </div>
        <p className="text-sm sm:text-base text-amber-950 leading-relaxed font-medium">
          {a.disclaimerText}
        </p>
        <div className="pt-2 flex flex-wrap items-center gap-4 text-xs font-bold text-amber-900">
          <span className="bg-amber-100/90 px-3 py-1.5 rounded-lg border border-amber-300">
            Ambulance: 108
          </span>
          <span className="bg-amber-100/90 px-3 py-1.5 rounded-lg border border-amber-300">
            National Emergency: 112
          </span>
          <span className="bg-amber-100/90 px-3 py-1.5 rounded-lg border border-amber-300">
            Primary Health Centre (PHC)
          </span>
        </div>
      </section>

    </div>
  );
}
