// import { useCallback, useEffect, useState } from 'react';

// const LOCALES = { en: 'en-IN', hi: 'hi-IN', te: 'te-IN' };
// const readVoices = () => (typeof window !== 'undefined' && 'speechSynthesis' in window ? window.speechSynthesis.getVoices() : []);

// export const useSpeech = () => {
//   const [voices, setVoices] = useState(readVoices);
//   const [isSpeaking, setIsSpeaking] = useState(false);
//   const [speechNotice, setSpeechNotice] = useState('');
//   const isSupported = typeof window !== 'undefined' && 'speechSynthesis' in window && typeof window.SpeechSynthesisUtterance !== 'undefined';

//   useEffect(() => {
//     if (!isSupported) return undefined;
//     const synthesis = window.speechSynthesis;
//     const updateVoices = () => setVoices(synthesis.getVoices());
//     synthesis.addEventListener?.('voiceschanged', updateVoices);
//     if (!synthesis.addEventListener) synthesis.onvoiceschanged = updateVoices;
//     return () => {
//       synthesis.removeEventListener?.('voiceschanged', updateVoices);
//       synthesis.cancel();
//     };
//   }, [isSupported]);

//   const stopSpeaking = useCallback(() => {
//     if (typeof window !== 'undefined' && 'speechSynthesis' in window) window.speechSynthesis.cancel();
//     setIsSpeaking(false);
//   }, []);

//   const speak = useCallback((text, langCode = 'en') => {
//     if (!isSupported || !text?.trim()) {
//       setSpeechNotice('unsupported');
//       return false;
//     }
//     const targetLocale = LOCALES[langCode] || LOCALES.en;
//     const availableVoices = voices.length ? voices : window.speechSynthesis.getVoices();
//     if (availableVoices.length === 0) {
//       setVoices([]);
//       setSpeechNotice('voice-unavailable');
//       return false;
//     }
//     const voice = availableVoices.find((candidate) => candidate.lang?.replace('_', '-').toLowerCase() === targetLocale.toLowerCase())
//       || availableVoices.find((candidate) => candidate.lang?.replace('_', '-').toLowerCase().startsWith(`${langCode}-`));
//     if (!voice) {
//       setSpeechNotice('voice-unavailable');
//       return false;
//     }

//     setSpeechNotice('');
//     window.speechSynthesis.cancel();
//     const utterance = new window.SpeechSynthesisUtterance(text.trim());
//     utterance.lang = targetLocale;
//     utterance.voice = voice;
//     utterance.rate = 0.95;
//     utterance.pitch = 1;
//     utterance.onstart = () => setIsSpeaking(true);
//     utterance.onend = () => setIsSpeaking(false);
//     utterance.onerror = () => {
//       setIsSpeaking(false);
//       setSpeechNotice('speak-error');
//     };
//     window.speechSynthesis.speak(utterance);
//     return true;
//   }, [isSupported, voices]);

//   return { isSupported, isSpeaking, speechNotice, speak, stopSpeaking, voices };
// };
import { useCallback, useEffect, useState } from 'react';

const LOCALES = { 
  en: 'en-IN', 
  hi: 'hi-IN', 
  te: 'te-IN' 
};

const readVoices = () => (typeof window !== 'undefined' && 'speechSynthesis' in window ? window.speechSynthesis.getVoices() : []);

export const useSpeech = () => {
  const [voices, setVoices] = useState(readVoices);
  const [isSpeaking, setIsSpeaking] = useState(false);
  const [speechNotice, setSpeechNotice] = useState('');
  const isSupported = typeof window !== 'undefined' && 'speechSynthesis' in window && typeof window.SpeechSynthesisUtterance !== 'undefined';

  useEffect(() => {
    if (!isSupported) return undefined;
    const synthesis = window.speechSynthesis;

    const updateVoices = () => {
      const v = synthesis.getVoices();
      if (v && v.length > 0) {
        setVoices(v);
      }
    };

    updateVoices();
    synthesis.addEventListener?.('voiceschanged', updateVoices);
    if (!synthesis.addEventListener) synthesis.onvoiceschanged = updateVoices;

    return () => {
      synthesis.removeEventListener?.('voiceschanged', updateVoices);
      try {
        synthesis.cancel();
      } catch (_) {}
    };
  }, [isSupported]);

  const stopSpeaking = useCallback(() => {
    if (typeof window !== 'undefined' && 'speechSynthesis' in window) {
      try {
        window.speechSynthesis.cancel();
      } catch (_) {}
    }
    setIsSpeaking(false);
  }, []);

  const speak = useCallback((text, langCode = 'en') => {
    if (!isSupported || !text?.trim()) {
      setSpeechNotice('unsupported');
      return false;
    }

    const synthesis = window.speechSynthesis;
    const targetLocale = LOCALES[langCode] || LOCALES.en;
    const availableVoices = voices.length ? voices : synthesis.getVoices();

    // Find the best voice matching language code or name
    let voice = availableVoices.find((v) => v.lang?.replace('_', '-').toLowerCase() === targetLocale.toLowerCase())
      || availableVoices.find((v) => v.lang?.replace('_', '-').toLowerCase().startsWith(`${langCode}-`))
      || availableVoices.find((v) => v.lang?.toLowerCase().startsWith(langCode));

    // Fallback: search by language name if system lists it differently
    if (!voice && langCode === 'hi') {
      voice = availableVoices.find((v) => /hindi|हिन्दी/i.test(v.name));
    } else if (!voice && langCode === 'te') {
      voice = availableVoices.find((v) => /telugu|తెలుగు/i.test(v.name));
    }

    setSpeechNotice('');
    try {
      synthesis.cancel(); // Stop prior speech
    } catch (_) {}

    const utterance = new window.SpeechSynthesisUtterance(text.trim());
    utterance.lang = targetLocale;
    if (voice) {
      utterance.voice = voice;
    }

    utterance.rate = 0.92;
    utterance.pitch = 1.0;

    utterance.onstart = () => setIsSpeaking(true);
    utterance.onend = () => setIsSpeaking(false);
    utterance.onerror = (e) => {
      setIsSpeaking(false);
      if (e.error !== 'interrupted' && e.error !== 'canceled') {
        setSpeechNotice(langCode === 'te' ? 'telugu-voice-notice' : 'speak-error');
      }
    };

    try {
      synthesis.speak(utterance);
      return true;
    } catch (err) {
      setIsSpeaking(false);
      setSpeechNotice('speak-error');
      return false;
    }
  }, [isSupported, voices]);

  return { isSupported, isSpeaking, speechNotice, speak, stopSpeaking, voices };
};