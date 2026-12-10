import React, { useCallback, useState } from 'react';
import { 
  Stethoscope, 
  Send, 
  RotateCcw, 
  Globe, 
  AlertCircle, 
  Loader2, 
  Volume2, 
  Square, 
  ShieldAlert, 
  Sparkles, 
  HelpCircle, 
  Pill,
  Clock,
  Activity,
  User,
  Mic,
  MicOff
} from 'lucide-react';
import { TRANSLATIONS } from '../translations';
import { getSymptomGuidance } from '../services/api';
import { useSpeech } from '../hooks/useSpeech';
import { useSpeechRecognition } from '../hooks/useSpeechRecognition';

export default function GuidancePage({ currentLang, onLanguageChange }) {
  const t = TRANSLATIONS[currentLang] || TRANSLATIONS.en;
  const { isSupported, isSpeaking, speechNotice, speak, stopSpeaking } = useSpeech();

  const [symptoms, setSymptoms] = useState('');
  const [duration, setDuration] = useState('');
  const [severity, setSeverity] = useState('');
  const [age, setAge] = useState('');
  const [loading, setLoading] = useState(false);
  const [errorAlert, setErrorAlert] = useState(null);
  const [guidanceResult, setGuidanceResult] = useState(null);

  const appendTranscript = useCallback((transcript) => {
    setSymptoms((previous) => [previous.trim(), transcript].filter(Boolean).join(' '));
  }, []);

  const { 
    supported: speechInputSupported, 
    isListening, 
    error: speechInputError, 
    startListening, 
    stopListening 
  } = useSpeechRecognition(currentLang, appendTranscript);

  const languages = [
    { code: 'en', label: 'English', native: 'English' },
    { code: 'hi', label: 'Hindi', native: 'हिन्दी' },
    { code: 'te', label: 'Telugu', native: 'తెలుగు' },
  ];

  const handleSubmit = async (e) => {
    if (e) e.preventDefault();
    const cleanSymptoms = symptoms.trim();

    if (!cleanSymptoms) {
      setErrorAlert(t.guidance.emptyAlert);
      return;
    }

    setErrorAlert(null);
    setLoading(true);

    try {
      const data = await getSymptomGuidance({
        symptoms: cleanSymptoms,
        duration: duration.trim(),
        severity: severity,
        age: age.trim(),
        language: currentLang
      });
      setGuidanceResult(data);
    } catch (err) {
      console.error("Triage API error:", err);
      setErrorAlert(t.guidance.errorAlert);
    } finally {
      setLoading(false);
    }
  };

  const handleClear = () => {
    setSymptoms('');
    setDuration('');
    setSeverity('');
    setAge('');
    setErrorAlert(null);
    setGuidanceResult(null);
    stopSpeaking();
  };

  const handleListen = () => {
    if (!guidanceResult) return;
    const parts = [
      guidanceResult.concern_summary,
      ...(guidanceResult.possible_explanations || []),
      ...(guidanceResult.home_care || []),
      ...(guidanceResult.when_to_see_doctor || []),
      ...(guidanceResult.warning_signs || []),
      guidanceResult.about_medicines
    ].filter(Boolean);
    speak(parts.join(". "), guidanceResult.language || currentLang);
  };

  const getSpeechInputErrorMessage = (err) => {
    if (err === 'permission') {
      return t.guidance.recognitionPermission || "Microphone access was denied. Allow microphone access or type your concern.";
    }
    if (err === 'unavailable-mic') {
      return t.guidance.micUnavailable || "No microphone detected. Please check audio settings or type.";
    }
    if (err === 'network') {
      return t.guidance.networkError || "Network issue during speech recognition. Please type your concern.";
    }
    if (err === 'language-unsupported') {
      return t.guidance.languageUnsupported || "Speech recognition in this language is not supported by your browser. Please type.";
    }
    if (err === 'no-speech') {
      return t.guidance.noSpeech || "No speech detected. Please speak clearly into your microphone.";
    }
    return t.guidance.recognitionError || "Speech input did not work. Please try again or type.";
  };

  return (
    <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-8 text-left">
      
      {/* Header bar */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 bg-white p-6 rounded-2xl border border-[#E2ECE6] shadow-xs">
        <div>
          <div className="flex items-center gap-2.5">
            <div className="w-10 h-10 rounded-xl bg-[#21856B] text-white flex items-center justify-center">
              <Stethoscope className="w-5 h-5" />
            </div>
            <h1 className="text-2xl font-bold text-[#153E35]">
              {t.guidance.title}
            </h1>
          </div>
          <p className="text-xs sm:text-sm text-[#536B63] mt-1">
            {t.guidance.subtitle}
          </p>
        </div>

        {/* Language selector */}
        <div className="flex items-center bg-[#F0FAF5] border border-[#C4DDD2] rounded-xl px-3 py-1.5 shadow-2xs w-fit">
          <Globe className="w-4 h-4 text-[#21856B] mr-2" />
          <select
            value={currentLang}
            onChange={(e) => onLanguageChange(e.target.value)}
            className="bg-transparent text-sm font-semibold text-[#153E35] focus-visible:outline focus-visible:outline-2 focus-visible:outline-[#21856B] cursor-pointer"
            aria-label="Change Language"
          >
            {languages.map((l) => (
              <option key={l.code} value={l.code}>
                {l.native}
              </option>
            ))}
          </select>
        </div>
      </div>

      {/* Symptom Input Form */}
      <form onSubmit={handleSubmit} className="bg-white p-6 sm:p-8 rounded-2xl border border-[#C4DDD2] shadow-sm space-y-5">
        
        {/* Free-text Symptoms Input */}
        <div className="space-y-1.5">
          <label htmlFor="symptomsText" className="block text-sm font-bold text-[#153E35]">
            {t.guidance.symptomsLabel} <span className="text-red-500">*</span>
          </label>
          <textarea
            id="symptomsText"
            rows={3}
            value={symptoms}
            onChange={(e) => setSymptoms(e.target.value)}
            placeholder={t.guidance.symptomsPlaceholder}
            disabled={loading}
            className="w-full min-w-0 p-3.5 bg-[#F8FAF8] border border-[#E2ECE6] rounded-xl text-sm sm:text-base text-[#20312B] placeholder:text-[#536B63]/60 focus-visible:outline focus-visible:outline-2 focus-visible:outline-[#21856B] focus:border-[#21856B] focus:bg-white resize-none"
          />

          {/* Microphone Dictation Controls */}
          <div className="flex flex-wrap items-center gap-3">
            {speechInputSupported ? (
              <button
                type="button"
                onClick={isListening ? stopListening : startListening}
                aria-pressed={isListening}
                className="inline-flex items-center gap-2 rounded-lg border border-[#C4DDD2] px-3 py-2 text-xs font-semibold text-[#153E35] hover:bg-[#E5F5ED] focus-visible:outline focus-visible:outline-2 focus-visible:outline-[#21856B]"
              >
                {isListening ? <MicOff className="h-4 w-4" /> : <Mic className="h-4 w-4" />}
                {isListening ? t.guidance.stopListeningBtn : t.guidance.dictateBtn}
              </button>
            ) : (
              <p className="text-xs text-[#536B63]">{t.guidance.recognitionUnsupported}</p>
            )}
            {speechInputError && (
              <p role="status" className="text-xs text-amber-800">
                {getSpeechInputErrorMessage(speechInputError)}
              </p>
            )}
          </div>
        </div>

        {/* Optional Age, Duration & Severity 3-Column Grid */}
        <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
          
          {/* Patient Age Field */}
          <div className="space-y-1.5">
            <label htmlFor="ageInput" className="block text-xs font-bold text-[#536B63] uppercase tracking-wider flex items-center gap-1.5">
              <User className="w-3.5 h-3.5 text-[#21856B]" />
              {t.guidance.ageLabel || "Patient Age"}
            </label>
            <input
              id="ageInput"
              type="text"
              value={age}
              onChange={(e) => setAge(e.target.value)}
              placeholder={t.guidance.agePlaceholder || "e.g. 5, 28, 65"}
              disabled={loading}
              className="w-full p-2.5 bg-[#F8FAF8] border border-[#E2ECE6] rounded-xl text-sm text-[#20312B] focus-visible:outline focus-visible:outline-2 focus-visible:outline-[#21856B] focus:border-[#21856B] focus:bg-white"
            />
          </div>

          {/* Duration */}
          <div className="space-y-1.5">
            <label htmlFor="durationInput" className="block text-xs font-bold text-[#536B63] uppercase tracking-wider flex items-center gap-1.5">
              <Clock className="w-3.5 h-3.5 text-[#21856B]" />
              {t.guidance.durationLabel}
            </label>
            <input
              id="durationInput"
              type="text"
              value={duration}
              onChange={(e) => setDuration(e.target.value)}
              placeholder={t.guidance.durationPlaceholder}
              disabled={loading}
              className="w-full p-2.5 bg-[#F8FAF8] border border-[#E2ECE6] rounded-xl text-sm text-[#20312B] focus-visible:outline focus-visible:outline-2 focus-visible:outline-[#21856B] focus:border-[#21856B] focus:bg-white"
            />
          </div>

          {/* Severity */}
          <div className="space-y-1.5">
            <label htmlFor="severitySelect" className="block text-xs font-bold text-[#536B63] uppercase tracking-wider flex items-center gap-1.5">
              <Activity className="w-3.5 h-3.5 text-[#21856B]" />
              {t.guidance.severityLabel}
            </label>
            <select
              id="severitySelect"
              value={severity}
              onChange={(e) => setSeverity(e.target.value)}
              disabled={loading}
              className="w-full p-2.5 bg-[#F8FAF8] border border-[#E2ECE6] rounded-xl text-sm text-[#20312B] focus-visible:outline focus-visible:outline-2 focus-visible:outline-[#21856B] focus:border-[#21856B] focus:bg-white cursor-pointer"
            >
              <option value="">{t.guidance.severityOptions.all}</option>
              <option value="Mild">{t.guidance.severityOptions.mild}</option>
              <option value="Moderate">{t.guidance.severityOptions.moderate}</option>
              <option value="Severe">{t.guidance.severityOptions.severe}</option>
            </select>
          </div>

        </div>

        {/* Form Action Buttons */}
        <div className="flex flex-wrap items-center justify-between gap-3 pt-2 border-t border-[#E2ECE6]">
          <span className="text-xs text-[#536B63]">
            Accepts free text in English, हिन्दी, or తెలుగు. Non-diagnostic.
          </span>

          <div className="flex items-center gap-3">
            <button
              type="button"
              onClick={handleClear}
              disabled={loading}
              className="inline-flex items-center gap-1.5 px-4 py-2.5 text-xs font-semibold text-[#536B63] hover:text-[#153E35] hover:bg-[#F0FAF5] border border-[#E2ECE6] rounded-xl transition-all focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-[#21856B]"
            >
              <RotateCcw className="w-3.5 h-3.5" />
              <span>{t.guidance.clearBtn}</span>
            </button>

            <button
              type="submit"
              disabled={loading || !symptoms.trim()}
              className="inline-flex items-center gap-2 bg-[#21856B] hover:bg-[#1b6d57] focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-[#153E35] disabled:opacity-50 disabled:cursor-not-allowed text-white font-bold text-sm px-6 py-2.5 rounded-xl shadow-xs hover:shadow-md transition-all active:scale-98"
            >
              {loading ? (
                <>
                  <Loader2 className="w-4 h-4 animate-spin" />
                  <span>{t.guidance.evaluatingBtn}</span>
                </>
              ) : (
                <>
                  <Send className="w-4 h-4" />
                  <span>{t.guidance.submitBtn}</span>
                </>
              )}
            </button>
          </div>
        </div>

      </form>

      {/* Error Alert */}
      {errorAlert && (
        <div className="bg-red-50 border border-red-200 text-red-800 p-4 rounded-xl flex items-center gap-3 text-sm animate-fadeIn">
          <AlertCircle className="w-5 h-5 text-red-600 shrink-0" />
          <span>{errorAlert}</span>
        </div>
      )}

      {/* Guidance Response Display */}
      {guidanceResult && (
        <div className={`rounded-2xl border shadow-sm overflow-hidden transition-all animate-fadeIn ${
          guidanceResult.is_emergency
            ? 'bg-[#FFF5F5] border-red-300 ring-2 ring-red-400/30'
            : 'bg-white border-[#E2ECE6]'
        }`}>
          
          {/* Header Bar */}
          <div className={`px-6 py-4 flex flex-wrap items-center justify-between gap-3 border-b ${
            guidanceResult.is_emergency
              ? 'bg-red-600 text-white'
              : 'bg-[#F0FAF5] text-[#153E35] border-[#E2ECE6]'
          }`}>
            <div className="flex items-center gap-2.5">
              {guidanceResult.is_emergency ? (
                <ShieldAlert className="w-5 h-5 text-white animate-bounce" />
              ) : (
                <Sparkles className="w-5 h-5 text-[#21856B]" />
              )}
              <span className="font-bold text-sm sm:text-base">
                {guidanceResult.is_emergency 
                  ? t.guidance.sections.emergencyAlertTitle 
                  : (guidanceResult.source === 'llm' ? 'AI Symptom Guidance' : 'Educational Health Guidance')}
              </span>
            </div>

            {/* TTS Listen Button */}
            <div className="flex items-center gap-2">
              {isSupported ? (
                <>
                  {isSpeaking ? (
                    <button
                      onClick={stopSpeaking}
                      className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-red-700 hover:bg-red-800 text-white text-xs font-semibold shadow-xs"
                    >
                      <Square className="w-3.5 h-3.5 fill-current" />
                      {t.guidance.stopBtn}
                    </button>
                  ) : (
                    <button
                      onClick={handleListen}
                      className={`inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold shadow-xs transition-all ${
                        guidanceResult.is_emergency
                          ? 'bg-white text-red-700 hover:bg-red-50'
                          : 'bg-[#21856B] hover:bg-[#1b6d57] text-white'
                      }`}
                    >
                      <Volume2 className="w-3.5 h-3.5" />
                      {t.guidance.listenBtn}
                    </button>
                  )}
                </>
              ) : (
                <span className="text-xs italic">{t.guidance.speechUnsupported}</span>
              )}
              {speechNotice && (
                <span role="status" className="max-w-xs text-xs text-amber-800">
                  {speechNotice === 'telugu-voice-notice'
                    ? (t.guidance.teluguVoiceNotice || "Telugu voice playback is limited by your browser/system. You can read the text response.")
                    : speechNotice === 'voice-unavailable'
                    ? (t.guidance.voiceUnavailable || "A voice for this language is unavailable on your system. You can read the response.")
                    : (t.guidance.speakError || "Speech playback encountered an error.")}
                </span>
              )}
            </div>
          </div>

          <div className="p-6 sm:p-8 space-y-6">

            {/* Emergency Prompt Banner */}
            {guidanceResult.is_emergency && (
              <div className="bg-red-100 border-l-4 border-red-600 p-4 rounded-r-xl">
                <div className="flex items-start gap-3">
                  <ShieldAlert className="w-6 h-6 text-red-600 shrink-0 mt-0.5" />
                  <div>
                    <h5 className="font-bold text-red-900 text-sm">
                      {t.guidance.sections.emergencyAlertTitle}
                    </h5>
                    <p className="text-sm text-red-800 mt-1">
                      {t.guidance.sections.emergencyAlertDesc}
                    </p>
                  </div>
                </div>
              </div>
            )}

            {/* 1. Summary of Concern */}
            {guidanceResult.concern_summary && (
              <div className="bg-[#F8FAF8] border border-[#E2ECE6] rounded-xl p-4">
                <h4 className="text-xs font-bold uppercase tracking-wider text-[#536B63] mb-1">
                  {t.guidance.sections.concern}
                </h4>
                <p className="text-base font-semibold text-[#153E35] leading-relaxed">
                  {guidanceResult.concern_summary}
                </p>
              </div>
            )}

            {/* 2. Possible Explanations */}
            {guidanceResult.possible_explanations && guidanceResult.possible_explanations.length > 0 && (
              <div className="space-y-2">
                <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-1">
                  <h4 className="text-sm font-bold text-[#153E35] flex items-center gap-2">
                    <HelpCircle className="w-4 h-4 text-[#21856B]" />
                    {t.guidance.sections.explanations}
                  </h4>
                  <span className="text-xs text-[#536B63] italic">
                    {t.guidance.sections.explanationsNote}
                  </span>
                </div>
                <ul className="grid grid-cols-1 gap-2 pt-1">
                  {guidanceResult.possible_explanations.map((exp, idx) => (
                    <li key={idx} className="flex items-start gap-2.5 text-sm text-[#20312B] bg-[#F8FAF8] p-3 rounded-lg border border-[#E2ECE6]">
                      <span className="w-2 h-2 rounded-full bg-[#21856B] shrink-0 mt-1.5" />
                      <span className="leading-relaxed">{exp}</span>
                    </li>
                  ))}
                </ul>
              </div>
            )}

            {/* 3. Safe Home-Care Measures */}
            {guidanceResult.home_care && guidanceResult.home_care.length > 0 && (
              <div className="space-y-2 bg-[#F0FAF5] border border-[#C4DDD2] p-4 rounded-xl">
                <h4 className="text-sm font-bold text-[#153E35] flex items-center gap-2">
                  <Sparkles className="w-4 h-4 text-[#21856B]" />
                  {t.guidance.sections.homeCare}
                </h4>
                <ul className="space-y-2 pt-1 text-sm text-[#20312B]">
                  {guidanceResult.home_care.map((care, idx) => (
                    <li key={idx} className="flex items-start gap-2">
                      <span className="text-[#21856B] font-bold">✓</span>
                      <span>{care}</span>
                    </li>
                  ))}
                </ul>
              </div>
            )}

            {/* 4. When to Consult a Healthcare Professional */}
            {guidanceResult.when_to_see_doctor && guidanceResult.when_to_see_doctor.length > 0 && (
              <div className="space-y-2 bg-amber-50/70 border border-amber-200/80 p-4 rounded-xl">
                <h4 className="text-sm font-bold text-amber-900 flex items-center gap-2">
                  <Stethoscope className="w-4 h-4 text-amber-700" />
                  {t.guidance.sections.whenDoctor}
                </h4>
                <ul className="space-y-2 pt-1 text-sm text-amber-950">
                  {guidanceResult.when_to_see_doctor.map((tip, idx) => (
                    <li key={idx} className="flex items-start gap-2">
                      <span className="text-amber-700 font-bold">•</span>
                      <span>{tip}</span>
                    </li>
                  ))}
                </ul>
              </div>
            )}

            {/* 5. Warning Signs Requiring Urgent Attention */}
            {guidanceResult.warning_signs && guidanceResult.warning_signs.length > 0 && (
              <div className="space-y-2 bg-red-50 border border-red-200 p-4 rounded-xl">
                <h4 className="text-sm font-bold text-red-800 flex items-center gap-2">
                  <AlertCircle className="w-4 h-4 text-red-600" />
                  {t.guidance.sections.warningSigns}
                </h4>
                <ul className="space-y-1.5 pt-1 text-sm text-red-900">
                  {guidanceResult.warning_signs.map((sign, idx) => (
                    <li key={idx} className="flex items-start gap-2 font-medium">
                      <span className="text-red-600 font-bold">!</span>
                      <span>{sign}</span>
                    </li>
                  ))}
                </ul>
              </div>
            )}

            {/* 6. About Medicines Note */}
            {guidanceResult.about_medicines && (
              <div className="p-3.5 bg-gray-50 border border-gray-200 rounded-xl flex items-start gap-3 text-xs text-[#536B63]">
                <Pill className="w-4 h-4 text-[#21856B] shrink-0 mt-0.5" />
                <div>
                  <span className="font-bold text-[#153E35] block">
                    {t.guidance.sections.medicines}
                  </span>
                  <p>{guidanceResult.about_medicines}</p>
                  <p className="italic">{t.guidance.sections.medicinesNote}</p>
                </div>
              </div>
            )}

          </div>

        </div>
      )}

    </div>
  );
}