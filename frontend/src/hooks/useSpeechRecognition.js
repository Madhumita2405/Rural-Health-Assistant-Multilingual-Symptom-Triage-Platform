// import { useCallback, useEffect, useRef, useState } from 'react';

// const LOCALES = { en: 'en-IN', hi: 'hi-IN', te: 'te-IN' };

// export const useSpeechRecognition = (language, onTranscript) => {
//   const recognitionRef = useRef(null);
//   const [isListening, setIsListening] = useState(false);
//   const [error, setError] = useState('');
//   const supported = typeof window !== 'undefined' && Boolean(window.SpeechRecognition || window.webkitSpeechRecognition);

//   useEffect(() => () => {
//     recognitionRef.current?.abort();
//   }, []);

//   const stopListening = useCallback(() => {
//     recognitionRef.current?.stop();
//     setIsListening(false);
//   }, []);

//   const startListening = useCallback(() => {
//     const Recognition = typeof window !== 'undefined' && (window.SpeechRecognition || window.webkitSpeechRecognition);
//     if (!Recognition) {
//       setError('unsupported');
//       return false;
//     }

//     recognitionRef.current?.abort();
//     const recognition = new Recognition();
//     recognitionRef.current = recognition;
//     recognition.lang = LOCALES[language] || LOCALES.en;
//     recognition.continuous = false;
//     recognition.interimResults = false;
//     recognition.onresult = (event) => {
//       const transcript = Array.from(event.results || [])
//         .map((result) => result[0]?.transcript || '')
//         .join(' ')
//         .trim();
//       if (transcript) onTranscript(transcript);
//     };
//     recognition.onerror = (event) => {
//       setError(event.error === 'not-allowed' || event.error === 'service-not-allowed' ? 'permission' : 'recognition');
//       setIsListening(false);
//     };
//     recognition.onend = () => setIsListening(false);

//     setError('');
//     setIsListening(true);
//     try {
//       recognition.start();
//       return true;
//     } catch {
//       setIsListening(false);
//       setError('recognition');
//       return false;
//     }
//   }, [language, onTranscript]);

//   return { supported, isListening, error, startListening, stopListening };
// };
import { useCallback, useEffect, useRef, useState } from 'react';

const LOCALES = { 
  en: 'en-IN', 
  hi: 'hi-IN', 
  te: 'te-IN' 
};

export const useSpeechRecognition = (language, onTranscript) => {
  const recognitionRef = useRef(null);
  const [isListening, setIsListening] = useState(false);
  const [error, setError] = useState('');
  
  // Detect standard SpeechRecognition or webkitSpeechRecognition
  const supported = typeof window !== 'undefined' && Boolean(window.SpeechRecognition || window.webkitSpeechRecognition);

  // Clean up on component unmount
  useEffect(() => {
    return () => {
      if (recognitionRef.current) {
        try {
          recognitionRef.current.abort();
        } catch (_) {}
      }
    };
  }, []);

  const stopListening = useCallback(() => {
    if (recognitionRef.current) {
      try {
        recognitionRef.current.stop();
      } catch (_) {}
    }
    setIsListening(false);
  }, []);

  const startListening = useCallback(() => {
    const Recognition = typeof window !== 'undefined' && (window.SpeechRecognition || window.webkitSpeechRecognition);
    if (!Recognition) {
      setError('unsupported');
      return false;
    }

    // Stop any existing active session before starting a new one
    if (recognitionRef.current) {
      try {
        recognitionRef.current.abort();
      } catch (_) {}
    }

    try {
      const recognition = new Recognition();
      recognitionRef.current = recognition;

      // Select target language locale (en-IN, hi-IN, or te-IN)
      recognition.lang = LOCALES[language] || LOCALES.en;
      recognition.continuous = false;
      recognition.interimResults = false;

      recognition.onstart = () => {
        setIsListening(true);
        setError('');
      };

      recognition.onresult = (event) => {
        const transcript = Array.from(event.results || [])
          .map((result) => result[0]?.transcript || '')
          .join(' ')
          .trim();
        if (transcript && onTranscript) {
          onTranscript(transcript);
        }
      };

      recognition.onerror = (event) => {
        setIsListening(false);
        const errType = event.error;
        if (errType === 'not-allowed' || errType === 'permission-denied') {
          setError('permission');
        } else if (errType === 'audio-capture') {
          setError('unavailable-mic');
        } else if (errType === 'network') {
          setError('network');
        } else if (errType === 'no-speech') {
          setError('no-speech');
        } else if (errType === 'language-not-supported') {
          setError('language-unsupported');
        } else {
          setError('recognition');
        }
      };

      recognition.onend = () => {
        setIsListening(false);
      };

      recognition.start();
      return true;
    } catch (e) {
      setIsListening(false);
      setError('recognition');
      return false;
    }
  }, [language, onTranscript]);

  return { supported, isListening, error, startListening, stopListening };
};