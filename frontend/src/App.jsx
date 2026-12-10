import React, { useState } from 'react';
import {
  BrowserRouter as Router,
  Routes,
  Route,
  Navigate,
} from 'react-router-dom';


import Navbar from './components/Navbar';
import Footer from './components/Footer';
import HomePage from './pages/HomePage';
import LoginPage from './pages/LoginPage';
import SignupPage from './pages/SignupPage';
import ProtectedRoute from './components/ProtectedRoute';
import AssistantPage from './pages/AssistantPage';
import TopicsPage from './pages/TopicsPage';
import GuidancePage from './pages/GuidancePage';
import DashboardPage from './pages/DashboardPage';
import AboutPage from './pages/AboutPage';

export default function App() {
  const [currentLang, setCurrentLang] = useState(() => {
    return (
      localStorage.getItem('rha_lang') ||
      localStorage.getItem('sehat_lang') ||
      'en'
    );
  });

  const [sessionQuestionCount, setSessionQuestionCount] = useState(0);

  const handleLanguageChange = (lang) => {
    setCurrentLang(lang);
    localStorage.setItem('rha_lang', lang);
    localStorage.setItem('sehat_lang', lang);
  };

  const handleQuestionAsked = () => {
    setSessionQuestionCount((prev) => prev + 1);
  };

  return (
    <Router>
      <div className="min-h-screen flex flex-col bg-[#F8FAF8] text-[#20312B] font-sans antialiased">

        <Routes>
          {/* Public routes: no login required */}
          <Route path="/login" element={<LoginPage />} />
          <Route path="/signup" element={<SignupPage />} />

          {/* Protected routes: login required */}
          <Route
            element={
              <ProtectedRoute />
            }
          >
            <Route
              path="*"
              element={
                <>
                  <Navbar
                    currentLang={currentLang}
                    onLanguageChange={handleLanguageChange}
                  />

                  <main className="flex-1">
                    <Routes>
                      <Route
                        path="/"
                        element={
                          <HomePage currentLang={currentLang} />
                        }
                      />

                      <Route
                        path="/assistant"
                        element={
                          <AssistantPage
                            currentLang={currentLang}
                            onLanguageChange={handleLanguageChange}
                            onQuestionAsked={handleQuestionAsked}
                          />
                        }
                      />

                      <Route
                        path="/guidance"
                        element={
                          <GuidancePage
                            currentLang={currentLang}
                            onLanguageChange={handleLanguageChange}
                          />
                        }
                      />

                      <Route
                        path="/topics"
                        element={
                          <TopicsPage currentLang={currentLang} />
                        }
                      />

                      <Route
                        path="/dashboard"
                        element={
                          <DashboardPage
                            currentLang={currentLang}
                            sessionQuestionCount={sessionQuestionCount}
                          />
                        }
                      />

                      <Route
                        path="/about"
                        element={
                          <AboutPage currentLang={currentLang} />
                        }
                      />

                      <Route
                        path="*"
                        element={<Navigate to="/" replace />}
                      />
                    </Routes>
                  </main>

                  <Footer currentLang={currentLang} />
                </>
              }
            />
          </Route>
        </Routes>
      </div>
    </Router>
  );
}
