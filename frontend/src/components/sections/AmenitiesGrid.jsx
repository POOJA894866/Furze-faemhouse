import React from 'react';
import Button from '../common/Button';
import '../../styles/sections/AmenitiesGrid.css';

/**
 * AmenitiesGrid Component
 * Section 5 - Amenities: 4-col icon grid on blue background
 */
const AmenitiesGrid = ({ data }) => {
  if (!data || !data.amenities) return null;

  const renderIcon = (iconName) => {
    const icons = {
      kitchen: (
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
          <path d="M3 9l1-1h16l1 1M3 9v11a1 1 0 001 1h16a1 1 0 001-1V9" />
          <circle cx="8" cy="14" r="1" />
          <circle cx="16" cy="14" r="1" />
        </svg>
      ),
      outdoor: (
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
          <path d="M12 2l9 5v11H3V7z" />
          <line x1="12" y1="2" x2="12" y2="18" />
        </svg>
      ),
      location: (
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
          <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2z" />
          <circle cx="12" cy="12" r="2" />
        </svg>
      ),
      room: (
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
          <rect x="3" y="3" width="18" height="18" rx="1" />
          <line x1="12" y1="3" x2="12" y2="21" />
          <line x1="3" y1="12" x2="21" y2="12" />
        </svg>
      )
    };
    return icons[iconName] || null;
  };

  return (
    <section id={data.id} className="amenities-grid">
      {/* Header */}
      <div className="amenities-grid__header">
        {data.tag && <span className="amenities-grid__tag">{data.tag}</span>}
        <h2 className="amenities-grid__heading">{data.heading}</h2>
        {data.subtitle && (
          <p className="amenities-grid__subtitle">{data.subtitle}</p>
        )}
      </div>

      {/* Amenities grid - 4 columns */}
      <div className="amenities-grid__items">
        {data.amenities.map((amenity, idx) => (
          <article key={idx} className="amenity-item">
            <div className="amenity-item__icon">
              {renderIcon(amenity.icon)}
            </div>
            <h3 className="amenity-item__heading">{amenity.heading}</h3>
            {amenity.body && (
              <p className="amenity-item__body">{amenity.body}</p>
            )}
            {amenity.note && (
              <p className="amenity-item__note">{amenity.note}</p>
            )}
            {amenity.cta && (
              <Button
                label={amenity.cta.label}
                href={amenity.cta.href}
                style={amenity.cta.style}
              />
            )}
          </article>
        ))}
      </div>

      {/* Footer CTA */}
      {data.footerCta && (
        <div className="amenities-grid__footer">
          <Button
            label={data.footerCta.label}
            href={data.footerCta.href}
            style={data.footerCta.style}
          />
        </div>
      )}
    </section>
  );
};

export default AmenitiesGrid;
