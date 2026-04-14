import React from 'react';
import '../../styles/Footer.css';

/**
 * Footer Component
 * Blue background with logo, navigation links, social icons, and legal links
 * 
 * Props:
 *   - footerData: object containing footer config from content.json
 */
const Footer = ({ footerData }) => {
  if (!footerData) return null;

  const { navLinks, socialLinks, legalLinks, copyright } = footerData;

  // SVG icon map for social platforms
  const getSocialIcon = (platform) => {
    const iconMap = {
      Facebook: (
        <svg viewBox="0 0 24 24" fill="currentColor">
          <path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z" />
        </svg>
      ),
      Instagram: (
        <svg viewBox="0 0 24 24" fill="currentColor">
          <rect x="2" y="2" width="20" height="20" rx="5" ry="5" fill="none" stroke="currentColor" strokeWidth="2" />
          <path d="M16 11.37A4 4 0 1112.63 8 4 4 0 0116 11.37Z" fill="none" stroke="currentColor" strokeWidth="2" />
          <circle cx="17.5" cy="6.5" r="1.5" fill="currentColor" />
        </svg>
      ),
      X: (
        <svg viewBox="0 0 24 24" fill="currentColor">
          <path d="M23 3a10.9 10.9 0 01-3.14 1.53 4.48 4.48 0 00-7.86 3v1A10.66 10.66 0 013 4s-4 9 5 13a11.64 11.64 0 01-7 2s9 5 20 5a9.5 9.5 0 00-9-5.5c4.75 2.25 7-7 7-7a10.6 10.6 0 01-3 1" />
        </svg>
      ),
      LinkedIn: (
        <svg viewBox="0 0 24 24" fill="currentColor">
          <path d="M16 8a6 6 0 016 6v7h-4v-7a2 2 0 00-2-2 2 2 0 00-2 2v7h-4v-7a6 6 0 016-6zM2 9h4v12H2z" />
          <circle cx="4" cy="4" r="2" />
        </svg>
      ),
      YouTube: (
        <svg viewBox="0 0 24 24" fill="currentColor">
          <path d="M23.498 6.186a3.016 3.016 0 00-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 00.502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 002.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 002.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z" />
        </svg>
      )
    };
    return iconMap[platform] || null;
  };

  return (
    <footer className="footer">
      {/* Footer main — logo, nav links, social icons */}
      <div className="footer__main">
        <div className="footer__logo">
          <div className="footer__logo-icon">
            <svg viewBox="0 0 24 24" fill="white">
              <circle cx="12" cy="12" r="10" fill="white" />
            </svg>
          </div>
          <span>Furze Farmhouse</span>
        </div>

        <nav className="footer__links">
          {navLinks && navLinks.map((link, idx) => (
            <a key={idx} href={link.href}>
              {link.label}
            </a>
          ))}
        </nav>

        <div className="footer__socials">
          {socialLinks && socialLinks.map((link, idx) => (
            <a key={idx} href={link.href} title={link.platform} className="footer__social-link">
              {getSocialIcon(link.platform)}
            </a>
          ))}
        </div>
      </div>

      {/* Footer bottom — copyright and legal links */}
      <div className="footer__bottom">
        <div className="footer__copyright">{copyright}</div>
        <div className="footer__legal">
          {legalLinks && legalLinks.map((link, idx) => (
            <a key={idx} href={link.href}>
              {link.label}
            </a>
          ))}
        </div>
      </div>
    </footer>
  );
};

export default Footer;
