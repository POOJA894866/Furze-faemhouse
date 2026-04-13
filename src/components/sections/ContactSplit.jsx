import React from 'react';
import Button from '../common/Button';
import '../../styles/sections/ContactSplit.css';

/**
 * ContactSplit Component
 * Section 14 - Contact: blue bg with info-left / map-right split
 */
const ContactSplit = ({ data }) => {
  if (!data) return null;

  const renderContactIcon = (iconName) => {
    const icons = {
      email: (
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
          <rect x="2" y="4" width="20" height="16" rx="2" />
          <path d="m22 7-8 5-8-5" />
        </svg>
      ),
      phone: (
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
          <path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z" />
        </svg>
      ),
      location: (
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
          <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2z" />
          <circle cx="12" cy="12" r="2" />
        </svg>
      )
    };
    return icons[iconName] || null;
  };

  return (
    <section id={data.id} className="contact-split">
      <div className="contact-split__container">
        {/* Left column - Contact info */}
        <div className="contact-split__info">
          {data.tag && (
            <span className="contact-split__tag">{data.tag}</span>
          )}
          <h2 className="contact-split__heading">{data.heading}</h2>
          {data.subtitle && (
            <p className="contact-split__subtitle">{data.subtitle}</p>
          )}

          {/* Contact items */}
          {data.contactItems && (
            <div className="contact-split__items">
              {data.contactItems.map((item, idx) => (
                <div key={idx} className="contact-item">
                  <div className="contact-item__icon">
                    {renderContactIcon(item.icon)}
                  </div>
                  <div className="contact-item__content">
                    <h4 className="contact-item__label">{item.label}</h4>
                    <p className="contact-item__sub">{item.sub}</p>
                    {item.value && (
                      <a
                        href={item.href}
                        className="contact-item__value"
                      >
                        {item.value}
                      </a>
                    )}
                    {item.cta && (
                      <Button
                        label={item.cta.label}
                        href={item.cta.href}
                        style={item.cta.style}
                        size={item.cta.size}
                      />
                    )}
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>

        {/* Right column - Map */}
        {data.map && (
          <div className="contact-split__map">
            <iframe
              src={data.map.embedUrl}
              title={data.map.alt}
              allowFullScreen=""
              loading="lazy"
              referrerPolicy="no-referrer-when-downgrade"
              className="contact-split__map-frame"
            ></iframe>
          </div>
        )}
      </div>
    </section>
  );
};

export default ContactSplit;
