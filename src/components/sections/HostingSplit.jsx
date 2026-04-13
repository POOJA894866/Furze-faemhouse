import React from 'react';
import Button from '../common/Button';
import '../../styles/sections/HostingSplit.css';

/**
 * HostingSplit Component
 * Section 8 - Hosting: blue bg with header, split layout (image + accordion)
 */
const HostingSplit = ({ data }) => {
  if (!data) return null;

  return (
    <section id={data.id} className="hosting-split">
      {/* Header section */}
      <div className="hosting__header">
        {data.tag && (
          <span className="hosting__tag">{data.tag}</span>
        )}
        <h2 className="hosting__heading">{data.heading}</h2>
        {data.subtitle && (
          <p className="hosting__subtitle">{data.subtitle}</p>
        )}

        {/* CTAs */}
        {data.ctas && data.ctas.length > 0 && (
          <div className="hosting__header-ctas">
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

      {/* Split layout - image left, accordion right */}
      <div className="hosting__split">
        {/* Image */}
        {data.image && (
          <div className="hosting__image">
            <img
              src={data.image.src}
              alt={data.image.alt}
              loading="lazy"
            />
          </div>
        )}

        {/* Accordion (always visible, no toggle required) */}
        {data.accordionItems && (
          <div className="hosting__accordion">
            {data.accordionItems.map((item, idx) => (
              <div key={idx} className="hosting__accordion-item">
                <h4 className="hosting__accordion-heading">
                  {item.heading}
                </h4>
                <p className="hosting__accordion-body">
                  {item.body}
                </p>
              </div>
            ))}
          </div>
        )}
      </div>
    </section>
  );
};

export default HostingSplit;
