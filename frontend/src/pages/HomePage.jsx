import React from 'react';
import { Link } from 'react-router-dom';
import { 
  HeartPulse, 
  Sparkles, 
  Stethoscope,
  Globe, 
  Volume2, 
  ArrowRight, 
  CheckCircle, 
} from 'lucide-react';
import { TRANSLATIONS } from '../translations';

export default function HomePage({ currentLang }) {
  const t = TRANSLATIONS[currentLang] || TRANSLATIONS.en;

  const scrollToHowItWorks = () => {
    const el = document.getElementById('how-it-works');
    if (el) {
      el.scrollIntoView({ behavior: 'smooth' });
    }
  };

  return (
    <div className="space-y-16 sm:space-y-24 pb-16">
      
      {/* Hero Section */}
      <section className="relative overflow-hidden pt-8 sm:pt-16">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-12 items-center">
            
            {/* Left Column: Text & CTAs */}
            <div className="lg:col-span-7 space-y-6 text-left">
              
              <div className="inline-flex items-center gap-2 bg-[#E5F5ED] border border-[#C4DDD2] px-3.5 py-1.5 rounded-full text-xs sm:text-sm font-semibold text-[#153E35] shadow-2xs">
                <Sparkles className="w-4 h-4 text-[#21856B]" />
                <span>{t.hero.badge}</span>
              </div>

              <h1 className="text-3xl sm:text-5xl lg:text-6xl font-extrabold text-[#153E35] tracking-tight leading-[1.15]">
                {t.hero.heading}
              </h1>

              <p className="text-base sm:text-lg text-[#536B63] max-w-2xl leading-relaxed">
                {t.hero.subtitle}
              </p>

              {/* Action Buttons */}
              <div className="flex flex-wrap items-center gap-4 pt-2">
                <Link
                  to="/assistant"
                  className="inline-flex items-center justify-center gap-2.5 bg-[#21856B] hover:bg-[#1b6d57] text-white px-6 py-3.5 rounded-xl font-bold text-base shadow-md hover:shadow-lg transition-all active:scale-98"
                >
                  <Sparkles className="w-5 h-5" />
                  {t.hero.ctaPrimary}
                  <ArrowRight className="w-4 h-4 ml-1" />
                </Link>

                <Link
                  to="/guidance"
                  className="inline-flex items-center justify-center gap-2 bg-[#E5F5ED] hover:bg-[#d8efe3] text-[#153E35] border border-[#C4DDD2] px-6 py-3.5 rounded-xl font-bold text-base shadow-xs transition-all"
                >
                  <Stethoscope className="w-5 h-5 text-[#21856B]" />
                  {t.hero.ctaGuidance}
                </Link>

                <button
                  onClick={scrollToHowItWorks}
                  className="inline-flex items-center justify-center gap-2 bg-white hover:bg-[#F0FAF5] text-[#536B63] hover:text-[#153E35] border border-[#E2ECE6] px-5 py-3.5 rounded-xl font-semibold text-base transition-all"
                >
                  {t.hero.ctaSecondary}
                </button>
              </div>

              {/* Key Trust Signals */}
              <div className="pt-4 flex flex-wrap items-center gap-6 text-xs sm:text-sm text-[#536B63] font-medium">
                <div className="flex items-center gap-2">
                  <CheckCircle className="w-4 h-4 text-[#21856B]" />
                  <span>Free-text symptom input</span>
                </div>
                <div className="flex items-center gap-2">
                  <CheckCircle className="w-4 h-4 text-[#21856B]" />
                  <span>Safe non-diagnostic guidance</span>
                </div>
                <div className="flex items-center gap-2">
                  <CheckCircle className="w-4 h-4 text-[#21856B]" />
                  <span>Emergency red-flag alerts</span>
                </div>
              </div>

            </div>

            {/* Right Column: Healthcare Card */}
            <div className="lg:col-span-5 relative">
              <div className="relative mx-auto max-w-md lg:max-w-none">
                
                {/* Decorative background glow */}
                <div className="absolute -top-10 -right-10 w-72 h-72 bg-[#E5F5ED] rounded-full blur-3xl opacity-70 pointer-events-none"></div>

                {/* Main Visual Card */}
                <div className="relative bg-white rounded-3xl p-6 sm:p-8 shadow-xl border border-[#E2ECE6]">
                  
                  {/* Mock Care Preview */}
                  <div className="flex items-center gap-3 pb-4 border-b border-[#E2ECE6]">
                    <div className="w-10 h-10 rounded-xl bg-[#21856B] text-white flex items-center justify-center font-bold">
                      <HeartPulse className="w-6 h-6" />
                    </div>
                    <div>
                      <h4 className="font-bold text-[#153E35] text-sm">Rural Health Assistant</h4>
                      <p className="text-xs text-[#536B63]">Community Health Session</p>
                    </div>
                    <span className="ml-auto w-2.5 h-2.5 rounded-full bg-emerald-500 animate-pulse"></span>
                  </div>

                  <div className="space-y-4 pt-5">
                    {/* User bubble */}
                    <div className="bg-[#E5F5ED] text-[#153E35] p-3.5 rounded-2xl rounded-tr-xs text-xs sm:text-sm font-medium self-end ml-8 shadow-2xs">
                      "I have a fever and body pain since yesterday. What should I do?"
                    </div>

                    {/* AI Response Preview bubble */}
                    <div className="bg-[#F8FAF8] border border-[#E2ECE6] p-4 rounded-2xl rounded-tl-xs text-xs sm:text-sm space-y-2 mr-4">
                      <div className="flex items-center justify-between text-xs font-bold text-[#21856B]">
                        <span className="flex items-center gap-1">
                          <Sparkles className="w-3.5 h-3.5" /> Structured Guidance
                        </span>
                        <span className="bg-[#E5F5ED] px-2 py-0.5 rounded text-[10px]">Verified Safe</span>
                      </div>
                      <p className="text-[#20312B] leading-relaxed text-xs">
                        <strong>Possible factors:</strong> Seasonal viral fever or infectious illness.
                      </p>
                      <p className="text-[#20312B] leading-relaxed text-xs">
                        <strong>Safe Care:</strong> Drink plenty of clean boiled water, ORS, rest in a cool room, use forehead cooling sponge.
                      </p>
                      <div className="pt-1 flex items-center gap-2 text-[11px] font-bold text-[#21856B]">
                        <Volume2 className="w-3.5 h-3.5" />
                        <span>Listen in English, हिन्दी & తెలుగు</span>
                      </div>
                    </div>
                  </div>

                  {/* Feature Highlights beneath */}
                  <div className="mt-6 pt-4 border-t border-[#E2ECE6] grid grid-cols-3 gap-2 text-center text-xs">
                    <div className="p-2 bg-[#F0FAF5] rounded-xl font-bold text-[#153E35]">
                      12 Guides
                    </div>
                    <div className="p-2 bg-[#F0FAF5] rounded-xl font-bold text-[#153E35]">
                      3 Languages
                    </div>
                    <div className="p-2 bg-[#F0FAF5] rounded-xl font-bold text-[#153E35]">
                      Voice TTS
                    </div>
                  </div>

                </div>

              </div>
            </div>

          </div>
        </div>
      </section>

      {/* 3 Core Feature Cards */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 sm:gap-8">
          
          {/* Card 1 */}
          <div className="bg-white rounded-2xl p-6 sm:p-8 border border-[#E2ECE6] shadow-sm hover:shadow-md transition-shadow text-left group">
            <div className="w-12 h-12 rounded-xl bg-[#E5F5ED] group-hover:bg-[#21856B] text-[#21856B] group-hover:text-white flex items-center justify-center transition-colors mb-5">
              <Stethoscope className="w-6 h-6" />
            </div>
            <h3 className="text-xl font-bold text-[#153E35] mb-2">
              {t.features.card1Title}
            </h3>
            <p className="text-sm text-[#536B63] leading-relaxed">
              {t.features.card1Desc}
            </p>
          </div>

          {/* Card 2 */}
          <div className="bg-white rounded-2xl p-6 sm:p-8 border border-[#E2ECE6] shadow-sm hover:shadow-md transition-shadow text-left group">
            <div className="w-12 h-12 rounded-xl bg-[#E5F5ED] group-hover:bg-[#21856B] text-[#21856B] group-hover:text-white flex items-center justify-center transition-colors mb-5">
              <Globe className="w-6 h-6" />
            </div>
            <h3 className="text-xl font-bold text-[#153E35] mb-2">
              {t.features.card2Title}
            </h3>
            <p className="text-sm text-[#536B63] leading-relaxed">
              {t.features.card2Desc}
            </p>
          </div>

          {/* Card 3 */}
          <div className="bg-white rounded-2xl p-6 sm:p-8 border border-[#E2ECE6] shadow-sm hover:shadow-md transition-shadow text-left group">
            <div className="w-12 h-12 rounded-xl bg-[#E5F5ED] group-hover:bg-[#21856B] text-[#21856B] group-hover:text-white flex items-center justify-center transition-colors mb-5">
              <Volume2 className="w-6 h-6" />
            </div>
            <h3 className="text-xl font-bold text-[#153E35] mb-2">
              {t.features.card3Title}
            </h3>
            <p className="text-sm text-[#536B63] leading-relaxed">
              {t.features.card3Desc}
            </p>
          </div>

        </div>
      </section>

      {/* 3-Step "How It Works" Section */}
      <section id="how-it-works" className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="bg-gradient-to-b from-[#F0FAF5] to-[#E5F5ED]/40 rounded-3xl p-8 sm:p-12 border border-[#C4DDD2]">
          
          <div className="text-center max-w-2xl mx-auto mb-12">
            <span className="text-xs font-bold uppercase tracking-wider text-[#21856B]">
              Step-by-Step Experience
            </span>
            <h2 className="text-2xl sm:text-4xl font-extrabold text-[#153E35] mt-2">
              {t.hero.stepsTitle}
            </h2>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            
            {/* Step 1 */}
            <div className="bg-white rounded-2xl p-6 border border-[#E2ECE6] shadow-xs text-left relative">
              <div className="w-8 h-8 rounded-full bg-[#21856B] text-white flex items-center justify-center font-bold text-sm mb-4">
                1
              </div>
              <h4 className="text-lg font-bold text-[#153E35] mb-2">
                {t.hero.step1Title}
              </h4>
              <p className="text-sm text-[#536B63] leading-relaxed">
                {t.hero.step1Desc}
              </p>
            </div>

            {/* Step 2 */}
            <div className="bg-white rounded-2xl p-6 border border-[#E2ECE6] shadow-xs text-left relative">
              <div className="w-8 h-8 rounded-full bg-[#21856B] text-white flex items-center justify-center font-bold text-sm mb-4">
                2
              </div>
              <h4 className="text-lg font-bold text-[#153E35] mb-2">
                {t.hero.step2Title}
              </h4>
              <p className="text-sm text-[#536B63] leading-relaxed">
                {t.hero.step2Desc}
              </p>
            </div>

            {/* Step 3 */}
            <div className="bg-white rounded-2xl p-6 border border-[#E2ECE6] shadow-xs text-left relative">
              <div className="w-8 h-8 rounded-full bg-[#21856B] text-white flex items-center justify-center font-bold text-sm mb-4">
                3
              </div>
              <h4 className="text-lg font-bold text-[#153E35] mb-2">
                {t.hero.step3Title}
              </h4>
              <p className="text-sm text-[#536B63] leading-relaxed">
                {t.hero.step3Desc}
              </p>
            </div>

          </div>

          <div className="mt-10 flex flex-wrap items-center justify-center gap-4">
            <Link
              to="/assistant"
              className="inline-flex items-center gap-2 bg-[#21856B] hover:bg-[#1b6d57] text-white px-8 py-3.5 rounded-xl font-bold text-sm shadow-md transition-all"
            >
              <Sparkles className="w-4 h-4" />
              {t.hero.ctaPrimary}
            </Link>
            <Link
              to="/guidance"
              className="inline-flex items-center gap-2 bg-white hover:bg-[#F0FAF5] text-[#153E35] border border-[#C4DDD2] px-6 py-3.5 rounded-xl font-bold text-sm shadow-xs transition-all"
            >
              <Stethoscope className="w-4 h-4 text-[#21856B]" />
              {t.hero.ctaGuidance}
            </Link>
          </div>

        </div>
      </section>

    </div>
  );
}
