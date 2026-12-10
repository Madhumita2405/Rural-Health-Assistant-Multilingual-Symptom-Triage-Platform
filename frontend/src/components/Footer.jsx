// import React from 'react';
// import { Link } from 'react-router-dom';
// import { HeartPulse, PhoneCall, ShieldAlert } from 'lucide-react';
// import { TRANSLATIONS } from '../translations';

// const CURRENT_YEAR = new Date().getFullYear();

// export default function Footer({ currentLang }) {
//   const t = TRANSLATIONS[currentLang] || TRANSLATIONS.en;

//   return (
//     <footer className="mt-auto bg-[#153E35] text-white">
//       {/* Disclaimer Strip */}
//       <div className="bg-[#102F28] border-b border-white/10 py-4 px-4 sm:px-6">
//         <div className="max-w-7xl mx-auto flex flex-col md:flex-row items-center gap-3 text-xs sm:text-sm text-emerald-100/90 text-center md:text-left">
//           <ShieldAlert className="w-5 h-5 text-emerald-400 shrink-0" />
//           <p className="leading-relaxed">
//             <span className="font-bold text-white uppercase tracking-wider mr-1">
//               {t.disclaimer.title}:
//             </span>
//             {t.disclaimer.text}
//           </p>
//         </div>
//       </div>

//       {/* Main Footer Content */}
//       <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
//         <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
          
//           {/* Brand Column */}
//           <div className="md:col-span-2 space-y-4">
//             <div className="flex items-center gap-3">
//               <div className="w-10 h-10 rounded-xl bg-[#21856B] flex items-center justify-center text-white shadow-md">
//                 <HeartPulse className="w-6 h-6" />
//               </div>
//               <div>
//                 <span className="text-xl sm:text-2xl font-bold tracking-tight text-white">
//                   {t.appName}
//                 </span>
//                 <span className="block text-xs text-emerald-200/80 -mt-1">
//                   {t.tagline}
//                 </span>
//               </div>
//             </div>
//             <p className="text-sm text-emerald-100/80 max-w-md leading-relaxed">
//               {t.footer.about}
//             </p>
            
//             <div className="inline-flex items-center gap-2.5 bg-white/10 px-4 py-2 rounded-xl text-xs sm:text-sm font-medium border border-white/15">
//               <PhoneCall className="w-4 h-4 text-emerald-300" />
//               <span>{t.footer.emergency}</span>
//             </div>
//           </div>

//           {/* Quick Links */}
//           <div className="space-y-3">
//             <h4 className="text-sm font-bold uppercase tracking-wider text-emerald-300">
//               Quick Navigation
//             </h4>
//             <ul className="space-y-2 text-sm text-emerald-100/80">
//               <li>
//                 <Link to="/" className="hover:text-white transition-colors flex items-center gap-1.5">
//                   • {t.nav.home}
//                 </Link>
//               </li>
//               <li>
//                 <Link to="/guidance" className="hover:text-white transition-colors flex items-center gap-1.5">
//                   • {t.nav.guidance}
//                 </Link>
//               </li>
//               <li>
//                 <Link to="/assistant" className="hover:text-white transition-colors flex items-center gap-1.5">
//                   • {t.nav.assistant}
//                 </Link>
//               </li>
//               <li>
//                 <Link to="/topics" className="hover:text-white transition-colors flex items-center gap-1.5">
//                   • {t.nav.topics}
//                 </Link>
//               </li>
//               <li>
//                 <Link to="/dashboard" className="hover:text-white transition-colors flex items-center gap-1.5">
//                   • {t.nav.dashboard}
//                 </Link>
//               </li>
//               <li>
//                 <Link to="/about" className="hover:text-white transition-colors flex items-center gap-1.5">
//                   • {t.nav.about}
//                 </Link>
//               </li>
//             </ul>
//           </div>

//           {/* Languages Supported */}
//           <div className="space-y-3">
//             <h4 className="text-sm font-bold uppercase tracking-wider text-emerald-300">
//               Supported Languages
//             </h4>
//             <div className="flex flex-wrap gap-2 text-xs">
//               <span className="bg-[#21856B]/60 px-3 py-1.5 rounded-lg border border-emerald-400/20 font-medium">
//                 English (en-IN)
//               </span>
//               <span className="bg-[#21856B]/60 px-3 py-1.5 rounded-lg border border-emerald-400/20 font-medium">
//                 हिन्दी (hi-IN)
//               </span>
//               <span className="bg-[#21856B]/60 px-3 py-1.5 rounded-lg border border-emerald-400/20 font-medium">
//                 తెలుగు (te-IN)
//               </span>
//             </div>
//             <p className="text-xs text-emerald-200/70 pt-2 leading-relaxed">
//               Designed with accessibility and safety rules for rural community members.
//             </p>
//           </div>

//         </div>

//         {/* Bottom copyright */}
//         <div className="mt-12 pt-6 border-t border-white/10 flex flex-col sm:flex-row items-center justify-between text-xs text-emerald-200/60 gap-4">
//           <p>© {CURRENT_YEAR} Rural Health Assistant — {t.footer.rights}</p>
//           <div className="flex items-center gap-4">
//             <span className="inline-block w-2 h-2 rounded-full bg-emerald-400 animate-ping"></span>
//             <span>Educational Guidance Active</span>
//           </div>
//         </div>
//       </div>
//     </footer>
//   );
// }
import React from 'react';
import { Link } from 'react-router-dom';
import {
  HeartPulse,
  PhoneCall,
  ShieldAlert,
  ArrowUpRight,
} from 'lucide-react';
import { TRANSLATIONS } from '../translations';

const CURRENT_YEAR = new Date().getFullYear();

export default function Footer({ currentLang }) {
  const t = TRANSLATIONS[currentLang] || TRANSLATIONS.en;

  const navLinks = [
    { to: '/', label: t.nav.home },
    { to: '/guidance', label: t.nav.guidance },
    { to: '/assistant', label: t.nav.assistant },
    { to: '/topics', label: t.nav.topics },
    { to: '/dashboard', label: t.nav.dashboard },
    { to: '/about', label: t.nav.about },
  ];

  const languages = [
    { code: 'en', label: 'English', native: 'English' },
    { code: 'hi', label: 'Hindi', native: 'हिन्दी' },
    { code: 'te', label: 'Telugu', native: 'తెలుగు' },
  ];

  return (
    <footer className="mt-auto bg-[#153E35] text-white">

      {/* Medical disclaimer */}
      <div className="bg-[#102F28] border-b border-white/10">
        <div className="max-w-[1400px] mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex items-start gap-3">
            <ShieldAlert className="w-5 h-5 text-emerald-400 shrink-0 mt-0.5" />

            <p className="text-xs sm:text-sm leading-relaxed text-emerald-100/90">
              <span className="font-bold text-white mr-1">
                {t.disclaimer.title}:
              </span>
              {t.disclaimer.text}
            </p>
          </div>
        </div>
      </div>

      {/* Main footer */}
      <div className="max-w-[1400px] mx-auto px-4 sm:px-6 lg:px-8 pt-10 pb-6">

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-9 lg:gap-12">

          {/* Project information */}
          <div className="lg:col-span-2 space-y-4">

            <Link
              to="/"
              className="inline-flex items-center gap-3 group"
            >
              <div className="w-11 h-11 rounded-xl bg-[#21856B] flex items-center justify-center text-white shadow-md shrink-0 group-hover:scale-105 transition-transform">
                <HeartPulse className="w-6 h-6" />
              </div>

              <div className="min-w-0">
                <h3 className="text-lg sm:text-xl font-bold tracking-tight text-white">
                  {t.appName}
                </h3>
                <p className="text-xs sm:text-sm text-emerald-200/80">
                  {t.tagline}
                </p>
              </div>
            </Link>

            <p className="text-sm text-emerald-100/80 leading-7 max-w-lg">
              {t.footer.about}
            </p>

            <div className="flex items-center gap-2 text-xs sm:text-sm text-emerald-200/80">
              <span className="w-2 h-2 rounded-full bg-emerald-400 shrink-0" />
              <span>
                Multilingual health education for rural communities
              </span>
            </div>
          </div>

          {/* Navigation */}
          <div>
            <h4 className="text-sm font-bold text-emerald-300 mb-4">
              Explore
            </h4>

            <nav className="grid grid-cols-1 gap-3">
              {navLinks.map((link) => (
                <Link
                  key={link.to}
                  to={link.to}
                  className="group flex items-center justify-between gap-2 text-sm text-emerald-100/80 hover:text-white transition-colors"
                >
                  <span>{link.label}</span>
                  <ArrowUpRight className="w-3.5 h-3.5 opacity-0 group-hover:opacity-100 transition-opacity shrink-0" />
                </Link>
              ))}
            </nav>
          </div>

          {/* Emergency information and languages */}
          <div className="space-y-6">

            <section>
              <h4 className="text-sm font-bold text-emerald-300 mb-4">
                Emergency Support
              </h4>

              <div className="rounded-xl border border-white/10 bg-white/5 p-4 space-y-3">
                <div className="flex items-center gap-2 text-sm font-semibold text-white">
                  <PhoneCall className="w-4 h-4 text-emerald-300 shrink-0" />
                  Emergency Helplines
                </div>

                <p className="text-sm text-emerald-100/80 leading-relaxed">
                  {t.footer.emergency}
                </p>

                <p className="text-xs text-emerald-200/70 leading-relaxed">
                  For a medical emergency, contact emergency services or go to the nearest hospital.
                </p>
              </div>
            </section>

            <section>
              <h4 className="text-sm font-bold text-emerald-300 mb-3">
                Available Languages
              </h4>

              <div className="flex flex-wrap gap-2">
                {languages.map((lang) => (
                  <span
                    key={lang.code}
                    className="inline-flex items-center bg-[#21856B]/50 px-3 py-1.5 rounded-lg border border-emerald-400/20 text-xs font-medium text-white"
                  >
                    {lang.native}
                  </span>
                ))}
              </div>
            </section>
          </div>
        </div>

        {/* Copyright and project note */}
        <div className="mt-9 pt-5 border-t border-white/10 flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3">

          <p className="text-xs leading-relaxed text-emerald-200/70">
            © {CURRENT_YEAR} {t.appName}. {t.footer.rights}
          </p>

          <Link
            to="/about"
            className="inline-flex items-center gap-1 text-xs text-emerald-200/80 hover:text-white transition-colors"
          >
            {t.nav.about}
            <ArrowUpRight className="w-3.5 h-3.5" />
          </Link>
        </div>
      </div>
    </footer>
  );
}