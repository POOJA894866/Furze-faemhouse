import React, { useState } from 'react';
import '../../styles/Navigation.css';
import Logo from '../../assets/Logo.png';  // ✅ import the logo

const Navigation = ({ data }) => {
  const [moreDropdownOpen, setMoreDropdownOpen] = useState(false);

  if (!data) return null;

  const { links, cta } = data;

  return (
    <nav className="nav">
      <div className="nav__inner">

        {/* Logo section */}
        <div className="nav__logo">
          <div className="nav__logo-icon">
            <img src={Logo} alt="Furze Farmhouse Logo" />  {/* ✅ use imported logo */}
          </div>
          <div className="nav__logo-name">
            <span>Furze</span>
            <span>Farmhouse</span>
          </div>
        </div>

        <div className="nav_pages">
          <ul className="nav__links">
            {links && links.map((link, idx) => (
              <li key={idx}>
                {link.hasDropdown ? (
                  <div
                    className="nav__more"
                    onClick={() => setMoreDropdownOpen(!moreDropdownOpen)}
                  >
                    <a href={link.href}>{link.label}</a>
                    <div className="nav__more-chevron">
                      <svg viewBox="0 0 24 24" stroke="currentColor" fill="none">
                        <polyline points="6 9 12 15 18 9"></polyline>
                      </svg>
                    </div>
                    {moreDropdownOpen && link.children?.length > 0 && (
                      <div className="nav__dropdown">
                        {link.children.map((child, childIdx) => (
                          <a key={childIdx} href={child.href}>{child.label}</a>
                        ))}
                      </div>
                    )}
                  </div>
                ) : (
                  <a href={link.href}>{link.label}</a>
                )}
              </li>
            ))}
          </ul>
          <a href={cta.href} className="nav__book">{cta.label}</a>
        </div>

      </div>
    </nav>
  );
};

export default Navigation;
