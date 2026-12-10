import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { 
  LayoutDashboard, 
  Sparkles, 
  BookOpen, 
  Globe, 
  ArrowRight, 
  CheckCircle2
} from 'lucide-react';
import { TRANSLATIONS } from '../translations';
import { getStats } from '../services/api';

export default function DashboardPage({ currentLang, sessionQuestionCount }) {
  const t = TRANSLATIONS[currentLang] || TRANSLATIONS.en;

  const [backendStats, setBackendStats] = useState(null);

  useEffect(() => {
    const fetchDashboardData = async () => {
      const stats = await getStats();
      if (stats) setBackendStats(stats);
    };
    fetchDashboardData();
  }, []);

  const languageLabels = {
    en: 'English (en-IN)',
    hi: 'हिन्दी - Hindi (hi-IN)',
    te: 'తెలుగు - Telugu (te-IN)'
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10 space-y-10 text-left">
      
      {/* Welcome Banner */}
      <div className="bg-gradient-to-r from-[#21856B] to-[#153E35] text-white p-8 sm:p-10 rounded-3xl shadow-md space-y-3">
        <div className="inline-flex items-center gap-2 bg-white/20 backdrop-blur-xs px-3.5 py-1.5 rounded-full text-xs font-bold uppercase tracking-wider">
          <LayoutDashboard className="w-4 h-4" />
          <span>Session Overview</span>
        </div>
        <h1 className="text-2xl sm:text-4xl font-extrabold tracking-tight">
          {t.dashboard.title}
        </h1>
        <p className="text-emerald-100/90 text-sm sm:text-base max-w-2xl">
          {t.dashboard.subtitle}
        </p>
      </div>

      {/* 3 Stat Metric Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
        
        {/* Metric 1: Session Questions */}
        <div className="bg-white p-6 rounded-2xl border border-[#E2ECE6] shadow-xs space-y-2">
          <span className="text-xs font-bold uppercase tracking-wider text-[#536B63]">
            {t.dashboard.statQuestions}
          </span>
          <div className="flex items-baseline gap-2">
            <span className="text-4xl font-extrabold text-[#21856B]">
              {sessionQuestionCount}
            </span>
            <span className="text-xs text-[#536B63]">in this tab</span>
          </div>
        </div>

        {/* Metric 2: Active Language */}
        <div className="bg-white p-6 rounded-2xl border border-[#E2ECE6] shadow-xs space-y-2">
          <span className="text-xs font-bold uppercase tracking-wider text-[#536B63]">
            {t.dashboard.statLanguage}
          </span>
          <div className="flex items-center gap-2 pt-1">
            <Globe className="w-5 h-5 text-[#21856B]" />
            <span className="text-base font-bold text-[#153E35]">
              {languageLabels[currentLang] || currentLang}
            </span>
          </div>
        </div>

        {/* Metric 3: Total Topics */}
        <div className="bg-white p-6 rounded-2xl border border-[#E2ECE6] shadow-xs space-y-2">
          <span className="text-xs font-bold uppercase tracking-wider text-[#536B63]">
            {t.dashboard.statTopics}
          </span>
          <div className="flex items-baseline gap-2">
            <span className="text-4xl font-extrabold text-[#153E35]">
              {backendStats?.total_topics || 13}
            </span>
            <span className="text-xs text-[#536B63]">guides</span>
          </div>
        </div>

      </div>

      {/* Quick Action Navigation Cards */}
      <div className="space-y-4">
        <h2 className="text-xl font-bold text-[#153E35]">
          {t.dashboard.quickActions}
        </h2>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          
          {/* Card A: Ask AI Assistant */}
          <div className="bg-white p-6 rounded-2xl border border-[#E2ECE6] shadow-xs hover:border-[#21856B] transition-all space-y-4 flex flex-col justify-between">
            <div className="space-y-2">
              <div className="w-11 h-11 rounded-xl bg-[#E5F5ED] text-[#21856B] flex items-center justify-center">
                <Sparkles className="w-6 h-6" />
              </div>
              <h3 className="text-lg font-bold text-[#153E35]">
                {t.dashboard.askCardTitle}
              </h3>
              <p className="text-sm text-[#536B63] leading-relaxed">
                {t.dashboard.askCardDesc}
              </p>
            </div>
            <Link
              to="/assistant"
              className="inline-flex items-center gap-2 text-sm font-bold text-[#21856B] hover:text-[#1b6d57] pt-2"
            >
              <span>{t.dashboard.openAssistant}</span>
              <ArrowRight className="w-4 h-4" />
            </Link>
          </div>

          {/* Card B: Symptom Guidance */}
          <div className="bg-white p-6 rounded-2xl border border-[#E2ECE6] shadow-xs hover:border-[#21856B] transition-all space-y-4 flex flex-col justify-between">
            <div className="space-y-2">
              <div className="w-11 h-11 rounded-xl bg-[#E5F5ED] text-[#21856B] flex items-center justify-center">
                <CheckCircle2 className="w-6 h-6" />
              </div>
              <h3 className="text-lg font-bold text-[#153E35]">
                {t.dashboard.guidanceCardTitle}
              </h3>
              <p className="text-sm text-[#536B63] leading-relaxed">
                {t.dashboard.guidanceCardDesc}
              </p>
            </div>
            <Link
              to="/guidance"
              className="inline-flex items-center gap-2 text-sm font-bold text-[#21856B] hover:text-[#1b6d57] pt-2"
            >
              <span>{t.dashboard.openGuidance}</span>
              <ArrowRight className="w-4 h-4" />
            </Link>
          </div>

          {/* Card C: Browse Topics */}
          <div className="bg-white p-6 rounded-2xl border border-[#E2ECE6] shadow-xs hover:border-[#21856B] transition-all space-y-4 flex flex-col justify-between">
            <div className="space-y-2">
              <div className="w-11 h-11 rounded-xl bg-[#E5F5ED] text-[#21856B] flex items-center justify-center">
                <BookOpen className="w-6 h-6" />
              </div>
              <h3 className="text-lg font-bold text-[#153E35]">
                {t.dashboard.topicsCardTitle}
              </h3>
              <p className="text-sm text-[#536B63] leading-relaxed">
                {t.dashboard.topicsCardDesc}
              </p>
            </div>
            <Link
              to="/topics"
              className="inline-flex items-center gap-2 text-sm font-bold text-[#21856B] hover:text-[#1b6d57] pt-2"
            >
              <span>{t.dashboard.openLibrary}</span>
              <ArrowRight className="w-4 h-4" />
            </Link>
          </div>

        </div>
      </div>

    </div>
  );
}
