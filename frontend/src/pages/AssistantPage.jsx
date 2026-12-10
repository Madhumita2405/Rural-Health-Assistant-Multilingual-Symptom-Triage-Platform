import React, { useCallback, useState, useRef, useEffect } from 'react';
import { 
  Sparkles, 
  Send, 
  Trash2, 
  Globe, 
  AlertCircle, 
  Loader2, 
  ShieldCheck,
  Bot,
  Mic,
  MicOff
} from 'lucide-react';
import { TRANSLATIONS } from '../translations';
import { sendChatMessage } from '../services/api';
import ResponseCard from '../components/ResponseCard';
import { useSpeechRecognition } from '../hooks/useSpeechRecognition';

export default function AssistantPage({ currentLang, onLanguageChange, onQuestionAsked }) {
  const t = TRANSLATIONS[currentLang] || TRANSLATIONS.en;
  
  const [inputText, setInputText] = useState('');
  const [loading, setLoading] = useState(false);
  const [chatHistory, setChatHistory] = useState([
    {
      id: 'welcome',
      type: 'ai',
      isWelcome: true,
      text: t.assistant.subtitle,
    }
  ]);
  const [errorAlert, setErrorAlert] = useState(null);
  const appendTranscript = useCallback((transcript) => {
    setInputText((previous) => [previous.trim(), transcript].filter(Boolean).join(' '));
  }, []);
  const { supported: speechInputSupported, isListening, error: speechInputError, startListening, stopListening } = useSpeechRecognition(currentLang, appendTranscript);

  const bottomRef = useRef(null);

  const languages = [
    { code: 'en', label: 'English', native: 'English' },
    { code: 'hi', label: 'Hindi', native: 'हिन्दी' },
    { code: 'te', label: 'Telugu', native: 'తెలుగు' },
  ];

  // Auto-scroll when new messages arrive
  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [chatHistory, loading]);

  const handleSubmit = async (e) => {
    if (e) e.preventDefault();
    const cleanText = inputText.trim();

    if (!cleanText) {
      setErrorAlert(t.assistant.emptyAlert);
      return;
    }

    setErrorAlert(null);
    setLoading(true);

    // 1. Add user message to history
    const userMessage = {
      id: `user-${Date.now()}`,
      type: 'user',
      text: cleanText,
      timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
    };

    setChatHistory(prev => [...prev, userMessage]);
    setInputText('');

    // Trigger dashboard session question counter
    if (onQuestionAsked) {
      onQuestionAsked();
    }

    try {
      const responseData = await sendChatMessage(cleanText, currentLang);
      
      const aiMessage = {
        id: `ai-${Date.now()}`,
        type: 'ai',
        data: responseData,
        timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
      };

      setChatHistory(prev => [...prev, aiMessage]);
    } catch (err) {
      console.error("Chat API error:", err);
      setErrorAlert(t.assistant.errorAlert);
      
      // Add friendly error response bubble
      setChatHistory(prev => [
        ...prev,
        {
          id: `ai-err-${Date.now()}`,
          type: 'error',
          text: t.assistant.errorAlert
        }
      ]);
    } finally {
      setLoading(false);
    }
  };

  const handlePromptClick = (prompt) => {
    setInputText(prompt);
  };

  const handleClearHistory = () => {
    setChatHistory([
      {
        id: 'welcome',
        type: 'ai',
        isWelcome: true,
        text: t.assistant.subtitle,
      }
    ]);
    setErrorAlert(null);
  };

  return (
    <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-6">
      
      {/* Header bar */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 bg-white p-6 rounded-2xl border border-[#E2ECE6] shadow-xs">
        <div>
          <div className="flex items-center gap-2.5">
            <div className="w-9 h-9 rounded-xl bg-[#21856B] text-white flex items-center justify-center">
              <Sparkles className="w-5 h-5" />
            </div>
            <h1 className="text-2xl font-bold text-[#153E35]">
              {t.assistant.title}
            </h1>
          </div>
          <p className="text-xs sm:text-sm text-[#536B63] mt-1">
            {t.assistant.subtitle}
          </p>
        </div>

        {/* Language selector & Clear buttons */}
        <div className="flex items-center gap-3">
          <div className="flex items-center bg-[#F0FAF5] border border-[#C4DDD2] rounded-xl px-3 py-1.5 shadow-2xs">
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
      </div>

      {/* Suggested Quick Prompts */}
      <div className="bg-[#F8FAF8] border border-[#E2ECE6] rounded-2xl p-4">
        <span className="text-xs font-bold text-[#536B63] uppercase tracking-wider block mb-2.5">
          {t.assistant.suggestedTitle}
        </span>
        <div className="flex flex-wrap gap-2">
          {t.assistant.suggested.map((prompt, idx) => (
            <button
              key={idx}
              onClick={() => handlePromptClick(prompt)}
              className="text-xs sm:text-sm text-[#153E35] bg-white hover:bg-[#E5F5ED] hover:border-[#21856B] border border-[#E2ECE6] px-3.5 py-1.5 rounded-xl font-medium transition-all shadow-2xs text-left focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-[#21856B]"
            >
              "{prompt}"
            </button>
          ))}
        </div>
      </div>

      {/* Error alert banner */}
      {errorAlert && (
        <div className="bg-red-50 border border-red-200 text-red-800 p-4 rounded-xl flex items-center gap-3 text-sm animate-fadeIn">
          <AlertCircle className="w-5 h-5 text-red-600 shrink-0" />
          <span>{errorAlert}</span>
        </div>
      )}

      {/* Chat Messages Display */}
      <div className="space-y-6 min-h-[300px]">
        {chatHistory.map((item) => {
          if (item.type === 'user') {
            return (
                <div key={item.id} className="flex min-w-0 justify-end">
                <div className="min-w-0 max-w-[92%] sm:max-w-2xl break-words bg-[#21856B] text-white p-4 rounded-2xl rounded-tr-xs shadow-xs text-sm sm:text-base leading-relaxed">
                  <p>{item.text}</p>
                  <span className="block text-[11px] text-emerald-200 mt-1 text-right">
                    {item.timestamp}
                  </span>
                </div>
              </div>
            );
          }

          if (item.isWelcome) {
            return (
              <div key={item.id} className="bg-white border border-[#E2ECE6] p-5 rounded-2xl shadow-2xs space-y-3">
                <div className="flex items-center gap-2 text-sm font-bold text-[#153E35]">
                  <Bot className="w-5 h-5 text-[#21856B]" />
                  <span>Welcome to Rural Health Assistant</span>
                </div>
                <p className="text-sm text-[#536B63] leading-relaxed">
                  You can describe any health question, symptom, or general feeling in your own words.
                  You do not need to choose from fixed lists. Try typing below in English, Hindi, or Telugu.
                </p>
                <div className="text-xs text-amber-800 bg-amber-50 p-3 rounded-xl border border-amber-200">
                  ⚠️ Note: Rural Health Assistant provides safe educational guidance and cannot provide personalized medical diagnoses or prescriptions.
                </div>
              </div>
            );
          }

          if (item.type === 'ai' && item.data) {
            return (
              <div key={item.id} className="w-full">
                <ResponseCard response={item.data} currentLang={currentLang} />
              </div>
            );
          }

          if (item.type === 'error') {
            return (
              <div key={item.id} className="bg-red-50 border border-red-200 p-4 rounded-xl text-red-700 text-sm">
                {item.text}
              </div>
            );
          }

          return null;
        })}

        {/* Loading Spinner Indicator */}
        {loading && (
          <div className="flex items-center gap-3 bg-white border border-[#E2ECE6] p-4 rounded-2xl shadow-xs w-fit">
            <Loader2 className="w-5 h-5 text-[#21856B] animate-spin" />
            <span className="text-sm font-semibold text-[#153E35]">
              {t.assistant.analyzingBtn}
            </span>
          </div>
        )}

        <div ref={bottomRef} />
      </div>

      {/* Free-text Input Form */}
      <form onSubmit={handleSubmit} className="sticky bottom-4 bg-white p-4 rounded-2xl border border-[#C4DDD2] shadow-lg space-y-3">
        <label htmlFor="healthConcernInput" className="sr-only">Describe your health concern</label>
        <textarea
          id="healthConcernInput"
          rows={3}
          value={inputText}
          onChange={(e) => setInputText(e.target.value)}
          placeholder={t.assistant.placeholder}
          disabled={loading}
          className="w-full min-w-0 p-3.5 bg-[#F8FAF8] border border-[#E2ECE6] rounded-xl text-sm sm:text-base text-[#20312B] placeholder:text-[#536B63]/60 focus-visible:outline focus-visible:outline-2 focus-visible:outline-[#21856B] focus:border-[#21856B] focus:bg-white resize-none"
          onKeyDown={(e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
              e.preventDefault();
              handleSubmit();
            }
          }}
        />

        <div className="flex flex-wrap items-center gap-3">
          {speechInputSupported ? (
            <button
              type="button"
              onClick={isListening ? stopListening : startListening}
              aria-pressed={isListening}
              className="inline-flex items-center gap-2 rounded-lg border border-[#C4DDD2] px-3 py-2 text-xs font-semibold text-[#153E35] hover:bg-[#E5F5ED] focus-visible:outline focus-visible:outline-2 focus-visible:outline-[#21856B]"
            >
              {isListening ? <MicOff className="h-4 w-4" /> : <Mic className="h-4 w-4" />}
              {isListening ? t.assistant.stopListeningBtn : t.assistant.dictateBtn}
            </button>
          ) : <p className="text-xs text-[#536B63]">{t.assistant.recognitionUnsupported}</p>}
          {speechInputError && <p role="status" className="text-xs text-amber-800">
            {speechInputError === 'permission' ? t.assistant.recognitionPermission : t.assistant.recognitionError}
          </p>}
        </div>

        
        <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 pt-1">
          <p className="text-xs text-[#536B63] flex items-center gap-1">
            <ShieldCheck className="w-4 h-4 text-[#21856B]" />
            <span>Non-diagnostic, privacy-friendly health education.</span>
          </p>

        <div className="flex flex-wrap items-center gap-2">
          <button
            type="button"
            onClick={handleClearHistory}
            className="inline-flex items-center gap-2 border border-[#E2ECE6] text-[#536B63] hover:text-red-600 hover:bg-red-50 hover:border-red-200 font-semibold text-sm px-4 py-2.5 rounded-xl transition-all focus-visible:outline focus-visible:outline-2 focus-visible:outline-[#21856B]"
            title="Clear conversation"
          >
            <Trash2 className="w-4 h-4" />
            <span>{t.assistant.clearBtn}</span>
          </button>

          <button
            type="submit"
            disabled={loading || !inputText.trim()}
            className="inline-flex items-center gap-2 bg-[#21856B] hover:bg-[#1b6d57] focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-[#153E35] disabled:opacity-50 disabled:cursor-not-allowed text-white font-bold text-sm px-6 py-2.5 rounded-xl shadow-xs hover:shadow-md transition-all active:scale-98"
          >
            {loading ? (
              <>
                <Loader2 className="w-4 h-4 animate-spin" />
                <span>{t.assistant.analyzingBtn}</span>
              </>
            ) : (
              <>
                <Send className="w-4 h-4" />
                <span>{t.assistant.analyzeBtn}</span>
              </>
            )}
          </button>
        </div>
      </div>

      </form>

    </div>
  );
}
