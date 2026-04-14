import React from 'react';
import Button from '../common/Button';
import '../../styles/sections/CtaHero.css';

/**
 * CtaHero Component
 * Section 13 - CTA Escape: centered content + wide image below
 */
const CtaHero = ({ data }) => {
  if (!data) return null;

  return (
    <section id={data.id} className="cta-hero">
      <div className="cta-hero__container">
        {/* Centered content */}
        <div className="cta-hero__content">
          <h2 className="cta-hero__heading">{data.heading}</h2>
          {data.subtitle && (
            <p className="cta-hero__subtitle">{data.subtitle}</p>
          )}

          {/* CTA buttons */}
          {data.ctas && data.ctas.length > 0 && (
            <div className="cta-hero__ctas">
              {data.ctas.map((cta, idx) => (
                <Button
                  key={idx}
                  label={cta.label}
                  href={cta.href}
                  style={cta.style}
                />
              ))}
            </div>
          )}
        </div>

        {/* Wide image below */}
        {data.image && (
          <div className="cta-hero__image">
            <img
              src={data.image.src}
              alt={data.image.alt}
              loading="lazy"
            />
          </div>
        )}
      </div>
    </section>
  );
};

export default CtaHero;
