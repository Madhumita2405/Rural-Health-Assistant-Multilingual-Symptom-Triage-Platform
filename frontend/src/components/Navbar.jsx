// // import React, { useState } from 'react';
// // import { Link, useLocation } from 'react-router-dom';
// // import { HeartPulse, Globe, Menu, X, Sparkles, Stethoscope, BookOpen, LayoutDashboard, Info, Home } from 'lucide-react';
// // import { TRANSLATIONS } from '../translations';

// // export default function Navbar({ currentLang, onLanguageChange }) {
// //   const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
// //   const location = useLocation();
// //   const t = TRANSLATIONS[currentLang] || TRANSLATIONS.en;

// //   const navLinks = [
// //     { to: '/', label: t.nav.home, icon: Home },
// //     { to: '/guidance', label: t.nav.guidance, icon: Stethoscope },
// //     { to: '/assistant', label: t.nav.assistant, icon: Sparkles },
// //     { to: '/topics', label: t.nav.topics, icon: BookOpen },
// //     { to: '/dashboard', label: t.nav.dashboard, icon: LayoutDashboard },
// //     { to: '/about', label: t.nav.about, icon: Info },
// //   ];

// //   const languages = [
// //     { code: 'en', label: 'English', native: 'English' },
// //     { code: 'hi', label: 'Hindi', native: 'हिन्दी' },
// //     { code: 'te', label: 'Telugu', native: 'తెలుగు' },
// //   ];

// //   return (
// //     <header className="sticky top-0 z-50 bg-white/95 backdrop-blur-md border-b border-[#E2ECE6] shadow-xs">
// //       <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
// //         <div className="flex items-center justify-between h-20">
          
// //           {/* Logo */}
// //           <Link to="/" className="flex items-center gap-3 group">
// //             <div className="w-11 h-11 rounded-xl bg-gradient-to-br from-[#21856B] to-[#153E35] flex items-center justify-center text-white shadow-md group-hover:scale-105 transition-transform">
// //               <HeartPulse className="w-6 h-6 animate-pulse" />
// //             </div>
// //             <div className="flex flex-col">
// //               <span className="text-xl sm:text-2xl font-bold tracking-tight text-[#153E35] flex items-center gap-1.5">
// //                 {t.appName}
// //                 <span className="inline-block w-2 h-2 rounded-full bg-[#21856B]"></span>
// //               </span>
// //               <span className="text-xs font-medium text-[#536B63] -mt-1 tracking-wide">
// //                 {t.tagline}
// //               </span>
// //             </div>
// //           </Link>

// //           {/* Desktop Navigation */}
// //           <nav className="hidden md:flex items-center gap-1 lg:gap-2">
// //             {navLinks.map((link) => {
// //               const Icon = link.icon;
// //               const isActive = location.pathname === link.to;
// //               return (
// //                 <Link
// //                   key={link.to}
// //                   to={link.to}
// //                   className={`flex items-center gap-2 px-3 py-2 rounded-lg text-sm font-semibold transition-all ${
// //                     isActive
// //                       ? 'bg-[#E5F5ED] text-[#153E35]'
// //                       : 'text-[#536B63] hover:text-[#153E35] hover:bg-[#F0FAF5]'
// //                   }`}
// //                 >
// //                   <Icon className={`w-4 h-4 ${isActive ? 'text-[#21856B]' : 'text-[#536B63]'}`} />
// //                   {link.label}
// //                 </Link>
// //               );
// //             })}
// //           </nav>

// //           {/* Language Selector & CTA */}
// //           <div className="hidden md:flex items-center gap-3">
// //             <div className="relative flex items-center bg-[#F0FAF5] border border-[#C4DDD2] rounded-xl px-2.5 py-1.5 shadow-2xs">
// //               <Globe className="w-4 h-4 text-[#21856B] mr-2" />
// //               <select
// //                 value={currentLang}
// //                 onChange={(e) => onLanguageChange(e.target.value)}
// //                 className="bg-transparent text-sm font-semibold text-[#153E35] focus:outline-hidden cursor-pointer"
// //                 aria-label="Select Language"
// //               >
// //                 {languages.map((lang) => (
// //                   <option key={lang.code} value={lang.code}>
// //                     {lang.native} ({lang.label})
// //                   </option>
// //                 ))}
// //               </select>
// //             </div>

// //             <Link
// //               to="/assistant"
// //               className="inline-flex items-center gap-2 bg-[#21856B] hover:bg-[#1b6d57] text-white text-sm font-semibold px-4 py-2.5 rounded-xl shadow-xs hover:shadow-md transition-all active:scale-98"
// //             >
// //               <Sparkles className="w-4 h-4" />
// //               {t.nav.askAI}
// //             </Link>
// //           </div>

// //           {/* Mobile menu button */}
// //           <div className="flex md:hidden items-center gap-2">
// //             <select
// //               value={currentLang}
// //               onChange={(e) => onLanguageChange(e.target.value)}
// //               className="bg-[#E5F5ED] text-xs font-semibold text-[#153E35] px-2 py-1.5 rounded-lg border border-[#C4DDD2] focus:outline-hidden"
// //               aria-label="Select Language"
// //             >
// //               {languages.map((lang) => (
// //                 <option key={lang.code} value={lang.code}>
// //                   {lang.native}
// //                 </option>
// //               ))}
// //             </select>

// //             <button
// //               onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
// //               className="p-2 rounded-lg text-[#153E35] hover:bg-[#E5F5ED] focus:outline-hidden"
// //               aria-label="Toggle menu"
// //             >
// //               {mobileMenuOpen ? <X className="w-6 h-6" /> : <Menu className="w-6 h-6" />}
// //             </button>
// //           </div>

// //         </div>
// //       </div>

// //       {/* Mobile dropdown menu */}
// //       {mobileMenuOpen && (
// //         <div className="md:hidden border-t border-[#E2ECE6] bg-white px-4 pt-3 pb-6 space-y-2 shadow-lg animate-fadeIn">
// //           {navLinks.map((link) => {
// //             const Icon = link.icon;
// //             const isActive = location.pathname === link.to;
// //             return (
// //               <Link
// //                 key={link.to}
// //                 to={link.to}
// //                 onClick={() => setMobileMenuOpen(false)}
// //                 className={`flex items-center gap-3 px-3.5 py-2.5 rounded-xl text-sm font-semibold ${
// //                   isActive
// //                     ? 'bg-[#E5F5ED] text-[#153E35]'
// //                     : 'text-[#536B63] hover:bg-[#F0FAF5]'
// //                 }`}
// //               >
// //                 <Icon className={`w-5 h-5 ${isActive ? 'text-[#21856B]' : 'text-[#536B63]'}`} />
// //                 {link.label}
// //               </Link>
// //             );
// //           })}
// //           <div className="pt-2">
// //             <Link
// //               to="/assistant"
// //               onClick={() => setMobileMenuOpen(false)}
// //               className="w-full flex items-center justify-center gap-2 bg-[#21856B] text-white py-3 rounded-xl font-semibold shadow-sm"
// //             >
// //               <Sparkles className="w-4 h-4" />
// //               {t.nav.askAI}
// //             </Link>
// //           </div>
// //         </div>
// //       )}
// //     </header>
// //   );
// // }
// import React, { useState } from 'react';
// import { Link, useLocation } from 'react-router-dom';
// import {
//   HeartPulse,
//   Globe,
//   Menu,
//   X,
//   Sparkles,
//   Stethoscope,
//   BookOpen,
//   LayoutDashboard,
//   Info,
//   Home,
// } from 'lucide-react';
// import { TRANSLATIONS } from '../translations';

// export default function Navbar({ currentLang, onLanguageChange }) {
//   const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
//   const location = useLocation();
//   const t = TRANSLATIONS[currentLang] || TRANSLATIONS.en;

//   const navLinks = [
//     { to: '/', label: t.nav.home, icon: Home },
//     { to: '/guidance', label: t.nav.guidance, icon: Stethoscope },
//     { to: '/assistant', label: t.nav.assistant, icon: Sparkles },
//     { to: '/topics', label: t.nav.topics, icon: BookOpen },
//     { to: '/dashboard', label: t.nav.dashboard, icon: LayoutDashboard },
//     { to: '/about', label: t.nav.about, icon: Info },
//   ];

//   const languages = [
//     { code: 'en', label: 'English', native: 'English' },
//     { code: 'hi', label: 'Hindi', native: 'हिन्दी' },
//     { code: 'te', label: 'Telugu', native: 'తెలుగు' },
//   ];

//   const isActive = (path) =>
//     location.pathname === path;

//   const closeMobileMenu = () =>
//     setMobileMenuOpen(false);

//   return (
//     <header className="sticky top-0 z-50 bg-white/95 backdrop-blur-md border-b border-[#E2ECE6] shadow-xs">
//       <div className="max-w-[1600px] mx-auto px-4 sm:px-6 xl:px-8">
//         <div className="flex items-center justify-between gap-4 min-h-20 py-3">

//           {/* Logo: fixed to the left */}
//           <Link
//             to="/"
//             onClick={closeMobileMenu}
//             className="flex items-center gap-2.5 shrink-0 group min-w-0"
//           >
//             <div className="w-11 h-11 rounded-xl bg-gradient-to-br from-[#21856B] to-[#153E35] flex items-center justify-center text-white shadow-md group-hover:scale-105 transition-transform shrink-0">
//               <HeartPulse className="w-6 h-6 animate-pulse" />
//             </div>

//             <div className="flex flex-col min-w-0">
//               <span className="text-lg sm:text-xl font-bold tracking-tight text-[#153E35] flex items-center gap-1.5 whitespace-nowrap">
//                 {t.appName}
//                 <span className="inline-block w-2 h-2 rounded-full bg-[#21856B] shrink-0" />
//               </span>
//               <span className="text-xs font-medium text-[#536B63] tracking-wide leading-4">
//                 {t.tagline}
//               </span>
//             </div>
//           </Link>

//           {/* Desktop navigation: centered */}
//           <nav className="hidden xl:flex flex-1 items-center justify-center gap-0.5 min-w-0">
//             {navLinks.map((link) => {
//               const Icon = link.icon;
//               const active = isActive(link.to);

//               return (
//                 <Link
//                   key={link.to}
//                   to={link.to}
//                   className={`inline-flex items-center justify-center gap-1.5 px-2 py-2 rounded-lg text-xs 2xl:text-sm font-semibold whitespace-nowrap transition-colors ${
//                     active
//                       ? 'bg-[#E5F5ED] text-[#153E35]'
//                       : 'text-[#536B63] hover:text-[#153E35] hover:bg-[#F0FAF5]'
//                   }`}
//                 >
//                   <Icon
//                     className={`w-4 h-4 shrink-0 ${
//                       active ? 'text-[#21856B]' : 'text-[#536B63]'
//                     }`}
//                   />
//                   {link.label}
//                 </Link>
//               );
//             })}
//           </nav>

//           {/* Language selector and Ask AI: aligned right */}
//           <div className="hidden xl:flex items-center justify-end gap-2 shrink-0">
//             <div className="flex items-center gap-1.5 bg-[#F0FAF5] border border-[#C4DDD2] rounded-xl px-2 py-2">
//               <Globe className="w-4 h-4 text-[#21856B] shrink-0" />

//               <select
//                 value={currentLang}
//                 onChange={(e) => onLanguageChange(e.target.value)}
//                 className="max-w-[145px] bg-transparent text-sm font-semibold text-[#153E35] focus:outline-hidden cursor-pointer"
//                 aria-label="Select Language"
//               >
//                 {languages.map((lang) => (
//                   <option key={lang.code} value={lang.code}>
//                     {lang.native} ({lang.label})
//                   </option>
//                 ))}
//               </select>
//             </div>

//             <Link
//               to="/assistant"
//               className="inline-flex items-center justify-center gap-2 bg-[#21856B] hover:bg-[#1b6d57] text-white text-sm font-semibold px-3 py-2.5 rounded-xl shadow-xs hover:shadow-md transition-all whitespace-nowrap"
//             >
//               <Sparkles className="w-4 h-4 shrink-0" />
//               {t.nav.askAI}
//             </Link>
//           </div>

//           {/* Compact menu for tablet and mobile */}
//           <div className="flex xl:hidden items-center gap-2 shrink-0">
//             <select
//               value={currentLang}
//               onChange={(e) => onLanguageChange(e.target.value)}
//               className="max-w-[120px] bg-[#E5F5ED] text-xs font-semibold text-[#153E35] px-2 py-2 rounded-lg border border-[#C4DDD2] focus:outline-hidden"
//               aria-label="Select Language"
//             >
//               {languages.map((lang) => (
//                 <option key={lang.code} value={lang.code}>
//                   {lang.native}
//                 </option>
//               ))}
//             </select>

//             <button
//               type="button"
//               onClick={() => setMobileMenuOpen((open) => !open)}
//               className="p-2 rounded-lg text-[#153E35] hover:bg-[#E5F5ED] focus:outline-hidden"
//               aria-label={mobileMenuOpen ? 'Close menu' : 'Open menu'}
//               aria-expanded={mobileMenuOpen}
//             >
//               {mobileMenuOpen
//                 ? <X className="w-6 h-6" />
//                 : <Menu className="w-6 h-6" />}
//             </button>
//           </div>
//         </div>
//       </div>

//       {/* Tablet and mobile dropdown */}
//       {mobileMenuOpen && (
//         <div className="xl:hidden border-t border-[#E2ECE6] bg-white px-4 sm:px-6 pt-3 pb-5 shadow-lg">
//           <nav className="max-w-[1600px] mx-auto grid grid-cols-1 sm:grid-cols-2 gap-2">
//             {navLinks.map((link) => {
//               const Icon = link.icon;
//               const active = isActive(link.to);

//               return (
//                 <Link
//                   key={link.to}
//                   to={link.to}
//                   onClick={closeMobileMenu}
//                   className={`flex items-center gap-3 px-3.5 py-3 rounded-xl text-sm font-semibold transition-colors ${
//                     active
//                       ? 'bg-[#E5F5ED] text-[#153E35]'
//                       : 'text-[#536B63] hover:bg-[#F0FAF5]'
//                   }`}
//                 >
//                   <Icon
//                     className={`w-5 h-5 shrink-0 ${
//                       active ? 'text-[#21856B]' : 'text-[#536B63]'
//                     }`}
//                   />
//                   {link.label}
//                 </Link>
//               );
//             })}

//             <Link
//               to="/assistant"
//               onClick={closeMobileMenu}
//               className="sm:col-span-2 flex items-center justify-center gap-2 bg-[#21856B] hover:bg-[#1b6d57] text-white py-3 rounded-xl font-semibold shadow-sm"
//             >
//               <Sparkles className="w-4 h-4" />
//               {t.nav.askAI}
//             </Link>
//           </nav>
//         </div>
//       )}
//     </header>
//   );
// }

import React, { useState } from 'react';
import { Link, useLocation, useNavigate } from 'react-router-dom';
import {
  HeartPulse,
  Globe,
  Menu,
  X,
  Sparkles,
  Stethoscope,
  BookOpen,
  LayoutDashboard,
  Info,
  Home,
  LogOut,
} from 'lucide-react';
import { TRANSLATIONS } from '../translations';

export default function Navbar({ currentLang, onLanguageChange }) {
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const location = useLocation();
  const navigate = useNavigate();

  const t = TRANSLATIONS[currentLang] || TRANSLATIONS.en;

  const navLinks = [
    { to: '/', label: t.nav.home, icon: Home },
    { to: '/guidance', label: t.nav.guidance, icon: Stethoscope },
    { to: '/assistant', label: t.nav.assistant, icon: Sparkles },
    { to: '/topics', label: t.nav.topics, icon: BookOpen },
    { to: '/dashboard', label: t.nav.dashboard, icon: LayoutDashboard },
    { to: '/about', label: t.nav.about, icon: Info },
  ];

  const languages = [
    { code: 'en', label: 'English', native: 'English' },
    { code: 'hi', label: 'Hindi', native: 'हिन्दी' },
    { code: 'te', label: 'Telugu', native: 'తెలుగు' },
  ];

  const isActive = (path) => location.pathname === path;

  const closeMobileMenu = () => setMobileMenuOpen(false);

  const handleLogout = () => {
    localStorage.removeItem('healthcareLoggedIn');
    closeMobileMenu();
    navigate('/login', { replace: true });
  };

  return (
    <header className="sticky top-0 z-50 bg-white/95 backdrop-blur-md border-b border-[#E2ECE6] shadow-xs">
      <div className="max-w-[1600px] mx-auto px-4 sm:px-6 xl:px-8">
        <div className="flex items-center justify-between gap-4 min-h-20 py-3">

          {/* Logo */}
          <Link
            to="/"
            onClick={closeMobileMenu}
            className="flex items-center gap-2.5 shrink-0 group min-w-0"
          >
            <div className="w-11 h-11 rounded-xl bg-gradient-to-br from-[#21856B] to-[#153E35] flex items-center justify-center text-white shadow-md group-hover:scale-105 transition-transform shrink-0">
              <HeartPulse className="w-6 h-6 animate-pulse" />
            </div>

            <div className="flex flex-col min-w-0">
              <span className="text-lg sm:text-xl font-bold tracking-tight text-[#153E35] flex items-center gap-1.5 whitespace-nowrap">
                {t.appName}
                <span className="inline-block w-2 h-2 rounded-full bg-[#21856B] shrink-0" />
              </span>

              <span className="text-xs font-medium text-[#536B63] tracking-wide leading-4">
                {t.tagline}
              </span>
            </div>
          </Link>

          {/* Desktop navigation */}
          <nav className="hidden xl:flex flex-1 items-center justify-center gap-0.5 min-w-0">
            {navLinks.map((link) => {
              const Icon = link.icon;
              const active = isActive(link.to);

              return (
                <Link
                  key={link.to}
                  to={link.to}
                  className={`inline-flex items-center justify-center gap-1.5 px-2 py-2 rounded-lg text-xs 2xl:text-sm font-semibold whitespace-nowrap transition-colors ${
                    active
                      ? 'bg-[#E5F5ED] text-[#153E35]'
                      : 'text-[#536B63] hover:text-[#153E35] hover:bg-[#F0FAF5]'
                  }`}
                >
                  <Icon
                    className={`w-4 h-4 shrink-0 ${
                      active ? 'text-[#21856B]' : 'text-[#536B63]'
                    }`}
                  />
                  {link.label}
                </Link>
              );
            })}
          </nav>

          {/* Language selector, Ask AI and Logout */}
          <div className="hidden xl:flex items-center justify-end gap-2 shrink-0">
            <div className="flex items-center gap-1.5 bg-[#F0FAF5] border border-[#C4DDD2] rounded-xl px-2 py-2">
              <Globe className="w-4 h-4 text-[#21856B] shrink-0" />

              <select
                value={currentLang}
                onChange={(e) => onLanguageChange(e.target.value)}
                className="max-w-[145px] bg-transparent text-sm font-semibold text-[#153E35] focus:outline-hidden cursor-pointer"
                aria-label="Select Language"
              >
                {languages.map((lang) => (
                  <option key={lang.code} value={lang.code}>
                    {lang.native} ({lang.label})
                  </option>
                ))}
              </select>
            </div>

            <Link
              to="/assistant"
              className="inline-flex items-center justify-center gap-2 bg-[#21856B] hover:bg-[#1b6d57] text-white text-sm font-semibold px-3 py-2.5 rounded-xl shadow-xs hover:shadow-md transition-all whitespace-nowrap"
            >
              <Sparkles className="w-4 h-4 shrink-0" />
              {t.nav.askAI}
            </Link>

            <button
              type="button"
              onClick={handleLogout}
              className="inline-flex items-center justify-center gap-2 border border-[#C4DDD2] text-[#153E35] hover:bg-[#F0FAF5] text-sm font-semibold px-3 py-2.5 rounded-xl transition-all whitespace-nowrap"
              title="Logout"
            >
              <LogOut className="w-4 h-4" />
              Logout
            </button>
          </div>

          {/* Tablet and mobile controls */}
          <div className="flex xl:hidden items-center gap-2 shrink-0">
            <select
              value={currentLang}
              onChange={(e) => onLanguageChange(e.target.value)}
              className="max-w-[120px] bg-[#E5F5ED] text-xs font-semibold text-[#153E35] px-2 py-2 rounded-lg border border-[#C4DDD2] focus:outline-hidden"
              aria-label="Select Language"
            >
              {languages.map((lang) => (
                <option key={lang.code} value={lang.code}>
                  {lang.native}
                </option>
              ))}
            </select>

            <button
              type="button"
              onClick={() => setMobileMenuOpen((open) => !open)}
              className="p-2 rounded-lg text-[#153E35] hover:bg-[#E5F5ED] focus:outline-hidden"
              aria-label={mobileMenuOpen ? 'Close menu' : 'Open menu'}
              aria-expanded={mobileMenuOpen}
            >
              {mobileMenuOpen
                ? <X className="w-6 h-6" />
                : <Menu className="w-6 h-6" />}
            </button>
          </div>
        </div>
      </div>

      {/* Tablet and mobile dropdown */}
      {mobileMenuOpen && (
        <div className="xl:hidden border-t border-[#E2ECE6] bg-white px-4 sm:px-6 pt-3 pb-5 shadow-lg">
          <nav className="max-w-[1600px] mx-auto grid grid-cols-1 sm:grid-cols-2 gap-2">
            {navLinks.map((link) => {
              const Icon = link.icon;
              const active = isActive(link.to);

              return (
                <Link
                  key={link.to}
                  to={link.to}
                  onClick={closeMobileMenu}
                  className={`flex items-center gap-3 px-3.5 py-3 rounded-xl text-sm font-semibold transition-colors ${
                    active
                      ? 'bg-[#E5F5ED] text-[#153E35]'
                      : 'text-[#536B63] hover:bg-[#F0FAF5]'
                  }`}
                >
                  <Icon
                    className={`w-5 h-5 shrink-0 ${
                      active ? 'text-[#21856B]' : 'text-[#536B63]'
                    }`}
                  />
                  {link.label}
                </Link>
              );
            })}

            <Link
              to="/assistant"
              onClick={closeMobileMenu}
              className="sm:col-span-2 flex items-center justify-center gap-2 bg-[#21856B] hover:bg-[#1b6d57] text-white py-3 rounded-xl font-semibold shadow-sm"
            >
              <Sparkles className="w-4 h-4" />
              {t.nav.askAI}
            </Link>

            {/* Mobile logout */}
            <button
              type="button"
              onClick={handleLogout}
              className="sm:col-span-2 flex items-center justify-center gap-2 border border-[#C4DDD2] text-[#153E35] hover:bg-[#F0FAF5] py-3 rounded-xl font-semibold transition-colors"
            >
              <LogOut className="w-4 h-4" />
              Logout
            </button>
          </nav>
        </div>
      )}
    </header>
  );
}
