import React from 'react';
import { 
  AlertTriangle, 
  HelpCircle, 
  CheckCircle2, 
  Stethoscope, 
  Pill, 
  Volume2, 
  Square, 
  ShieldAlert, 
  Sparkles, 
  Info,
} from 'lucide-react';
import { TRANSLATIONS } from '../translations';
import { useSpeech } from '../hooks/useSpeech';

export default function ResponseCard({ response, currentLang }) {
  const t = TRANSLATIONS[currentLang] || TRANSLATIONS.en;
  const { isSupported, isSpeaking, speechNotice, speak, stopSpeaking } = useSpeech();

  if (!response) return null;

  const isEmergency = response.is_emergency;

  // Prepare readable speech text summary
  const getSpokenText = () => {
    return [
      response.concern_summary,
      response.possible_explanations?.join('. '),
      response.common_symptoms?.join('. '),
      response.home_care?.join('. '),
      response.when_to_see_doctor?.join('. '),
      response.warning_signs?.join('. '),
      response.about_medicines,
      response.follow_up_question
    ].filter(Boolean).join('. ');
  };

  const handleListen = () => {
    speak(getSpokenText(), response.language || currentLang);
  };

  return (
    <div className={`min-w-0 w-full break-words rounded-2xl shadow-sm border transition-all overflow-hidden ${
      isEmergency 
        ? 'bg-[#FFF5F5] border-red-300 ring-2 ring-red-400/30' 
        : 'bg-white border-[#E2ECE6]'
    }`}>
      
      {/* Header bar with Source Badge & Voice Controls */}
      <div className={`min-w-0 px-5 py-3.5 flex flex-wrap items-center justify-between gap-3 border-b ${
        isEmergency 
          ? 'bg-red-500 text-white' 
          : 'bg-[#F0FAF5] text-[#153E35] border-[#E2ECE6]'
      }`}>
        <div className="flex items-center gap-2">
          {isEmergency ? (
            <ShieldAlert className="w-5 h-5 text-white animate-bounce" />
          ) : (
            <Sparkles className="w-5 h-5 text-[#21856B]" />
          )}
          <span className="font-bold text-sm tracking-wide">
            {isEmergency ? t.assistant.sections.sourceBadgeEmergency : (
              response.source === 'llm' 
                ? t.assistant.sections.sourceBadgeLlm 
                : t.assistant.sections.sourceBadgeFallback
            )}
          </span>
          <span className={`text-xs px-2 py-0.5 rounded-full font-medium ${
            isEmergency 
              ? 'bg-white/20 text-white' 
              : 'bg-[#E5F5ED] text-[#21856B] border border-[#C4DDD2]'
          }`}>
            {response.language?.toUpperCase() || currentLang.toUpperCase()}
          </span>
        </div>

        {/* Text-to-Speech Controls */}
        <div className="flex items-center gap-2">
          {isSupported ? (
            <>
              {isSpeaking ? (
                <button
                  onClick={stopSpeaking}
                  className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-red-600 hover:bg-red-700 text-white text-xs font-semibold shadow-xs transition-colors focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-[#153E35]"
                >
                  <Square className="w-3.5 h-3.5 fill-current" />
                  {t.assistant.stopBtn}
                </button>
              ) : (
                <button
                  onClick={handleListen}
                  className={`inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold transition-all shadow-xs focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-[#153E35] ${
                    isEmergency 
                      ? 'bg-white text-red-700 hover:bg-red-50' 
                      : 'bg-[#21856B] hover:bg-[#1b6d57] text-white'
                  }`}
                >
                  <Volume2 className="w-3.5 h-3.5" />
                  {t.assistant.listenBtn}
                </button>
              )}
            </>
          ) : (
            <span className="text-xs text-[#536B63] italic">
              {t.assistant.speechUnsupported}
            </span>
          )}
          {speechNotice && <span role="status" className="max-w-xs text-xs text-amber-800">
            {speechNotice === 'voice-unavailable' ? t.assistant.voiceUnavailable : t.assistant.speakError}
          </span>}
        </div>
      </div>

      {/* Main Content Sections */}
      <div className="min-w-0 p-4 sm:p-6 space-y-6">

        {/* 1. Your Concern */}
        {response.concern_summary && (
          <div className="bg-[#F8FAF8] border border-[#E2ECE6] rounded-xl p-4">
            <h4 className="text-xs font-bold uppercase tracking-wider text-[#536B63] mb-1 flex items-center gap-1.5">
              <Info className="w-4 h-4 text-[#21856B]" />
              {t.assistant.sections.concern}
            </h4>
            <p className="text-base font-semibold text-[#153E35] leading-relaxed">
              {response.concern_summary}
            </p>
          </div>
        )}

        {/* Emergency Alert Banner if Emergency */}
        {isEmergency && (
          <div className="bg-red-100 border-l-4 border-red-600 p-4 rounded-r-xl">
            <div className="flex items-start gap-3">
              <ShieldAlert className="w-6 h-6 text-red-600 shrink-0 mt-0.5" />
              <div>
                <h5 className="font-bold text-red-900 text-sm">
                  URGENT ACTION RECOMMENDED
                </h5>
                <p className="text-sm text-red-800 mt-1">
                  Call emergency services (108 / 112) or reach your nearest emergency hospital immediately.
                </p>
              </div>
            </div>
          </div>
        )}

        {/* 2. Possible Explanations */}
        {response.possible_explanations && response.possible_explanations.length > 0 && (
          <div className="space-y-2">
            <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-1">
              <h4 className="text-sm font-bold text-[#153E35] flex items-center gap-2">
                <HelpCircle className="w-4 h-4 text-[#21856B]" />
                {t.assistant.sections.explanations}
              </h4>
              <span className="text-xs text-[#536B63] italic">
                {t.assistant.sections.explanationsNote}
              </span>
            </div>
            <ul className="grid grid-cols-1 gap-2 pt-1">
              {response.possible_explanations.map((item, idx) => (
                <li key={idx} className="flex items-start gap-2.5 text-sm text-[#20312B] bg-[#F8FAF8] p-3 rounded-lg border border-[#E2ECE6]">
                  <span className="w-2 h-2 rounded-full bg-[#21856B] shrink-0 mt-1.5" />
                  <span className="leading-relaxed">{item}</span>
                </li>
              ))}
            </ul>
          </div>
        )}

        {/* 3. Common Symptoms */}
        {response.common_symptoms && response.common_symptoms.length > 0 && (
          <div className="space-y-2">
            <h4 className="text-sm font-bold text-[#153E35] flex items-center gap-2">
              <CheckCircle2 className="w-4 h-4 text-[#21856B]" />
              {t.assistant.sections.symptoms}
            </h4>
            <div className="flex flex-wrap gap-2 pt-1">
              {response.common_symptoms.map((sym, idx) => (
                <span key={idx} className="bg-[#E5F5ED] text-[#153E35] text-xs font-medium px-3 py-1.5 rounded-lg border border-[#C4DDD2]">
                  {sym}
                </span>
              ))}
            </div>
          </div>
        )}

        {/* 4. Safe Home Care */}
        {response.home_care && response.home_care.length > 0 && (
          <div className="space-y-2 bg-[#F0FAF5] border border-[#C4DDD2] p-4 rounded-xl">
            <h4 className="text-sm font-bold text-[#153E35] flex items-center gap-2">
              <Sparkles className="w-4 h-4 text-[#21856B]" />
              {t.assistant.sections.homeCare}
            </h4>
            <ul className="space-y-2 pt-1 text-sm text-[#20312B]">
              {response.home_care.map((care, idx) => (
                <li key={idx} className="flex items-start gap-2">
                  <span className="text-[#21856B] font-bold">✓</span>
                  <span>{care}</span>
                </li>
              ))}
            </ul>
          </div>
        )}

        {/* 5. When to See a Doctor */}
        {response.when_to_see_doctor && response.when_to_see_doctor.length > 0 && (
          <div className="space-y-2 bg-amber-50/60 border border-amber-200/80 p-4 rounded-xl">
            <h4 className="text-sm font-bold text-amber-900 flex items-center gap-2">
              <Stethoscope className="w-4 h-4 text-amber-700" />
              {t.assistant.sections.whenDoctor}
            </h4>
            <ul className="space-y-2 pt-1 text-sm text-amber-950">
              {response.when_to_see_doctor.map((tip, idx) => (
                <li key={idx} className="flex items-start gap-2">
                  <span className="text-amber-700 font-bold">•</span>
                  <span>{tip}</span>
                </li>
              ))}
            </ul>
          </div>
        )}

        {/* 6. Emergency Warning Signs */}
        {response.warning_signs && response.warning_signs.length > 0 && (
          <div className="space-y-2 bg-red-50 border border-red-200 p-4 rounded-xl">
            <h4 className="text-sm font-bold text-red-800 flex items-center gap-2">
              <AlertTriangle className="w-4 h-4 text-red-600" />
              {t.assistant.sections.warningSigns}
            </h4>
            <ul className="space-y-1.5 pt-1 text-sm text-red-900">
              {response.warning_signs.map((sign, idx) => (
                <li key={idx} className="flex items-start gap-2">
                  <span className="text-red-600 font-bold">!</span>
                  <span className="font-medium">{sign}</span>
                </li>
              ))}
            </ul>
          </div>
        )}

        {/* 7. About Medicines */}
        {response.about_medicines && (
          <div className="p-3.5 bg-gray-50 border border-gray-200 rounded-xl flex items-start gap-3 text-xs text-[#536B63]">
            <Pill className="w-4 h-4 text-[#21856B] shrink-0 mt-0.5" />
            <div className="space-y-0.5">
              <span className="font-bold text-[#153E35] block">
                {t.assistant.sections.medicines}
              </span>
              <p>{response.about_medicines}</p>
              <p className="italic">{t.assistant.sections.medicinesNote}</p>
            </div>
          </div>
        )}

        {/* Follow-up question if any */}
        {response.follow_up_question && (
          <div className="bg-[#E5F5ED] border border-[#C4DDD2] p-3.5 rounded-xl flex items-start gap-2.5 text-xs sm:text-sm text-[#153E35]">
            <HelpCircle className="w-4 h-4 text-[#21856B] shrink-0 mt-0.5" />
            <div>
              <span className="font-bold">{t.assistant.sections.followUp}: </span>
              <span>{response.follow_up_question}</span>
            </div>
          </div>
        )}

      </div>
    </div>
  );
}
