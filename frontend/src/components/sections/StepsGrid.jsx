import React from 'react';
import '../../styles/sections/StepsGrid.css';

/**
 * StepsGrid Component
 * Section 4 - Process: dashed border container with 3-step cards
 */
const StepsGrid = ({ data }) => {
  if (!data || !data.steps) return null;

  return (
    <section id={data.id} className="steps-grid">
      {/* Header with tag, heading, subtitle */}
      <div className="steps-grid__header">
        {data.tag && <span className="steps-grid__tag">{data.tag}</span>}
        <h2 className="steps-grid__heading">{data.heading}</h2>
        {data.subtitle && (
          <p className="steps-grid__subtitle">{data.subtitle}</p>
        )}
      </div>

      {/* Steps container with dashed border */}
      <div className="steps-grid__container">
        {data.steps.map((step, idx) => (
          <article key={idx} className="step-card">
            <div className="step-card__image-wrapper">
              {step.image && (
                <img
                  src={step.image.src}
                  alt={step.image.alt}
                  className="step-card__image"
                  loading="lazy"
                />
              )}
              <div className="step-card__overlay"></div>
              <div className="step-card__content">
                <span className="step-card__number">{step.number}</span>
                <h3 className="step-card__heading">{step.heading}</h3>
                <p className="step-card__subline">{step.subline}</p>
                {step.cta && (
                  <a href={step.cta.href} className="step-card__cta">
                    {step.cta.label}
                  </a>
                )}
              </div>
            </div>
          </article>
        ))}
      </div>
    </section>
  );
};

export default StepsGrid;
