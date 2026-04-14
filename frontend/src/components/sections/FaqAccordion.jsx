import React, { useState } from 'react';
import Button from '../common/Button';
import '../../styles/sections/FaqAccordion.css';

/**
 * FaqAccordion Component
 * Section 12 - FAQ: accordion with first item open by default
 */
const FaqAccordion = ({ data }) => {
  if (!data || !data.items) return null;

  // Initialize state with first item open
  const [openIndex, setOpenIndex] = useState(0);

  const toggleItem = (idx) => {
    setOpenIndex(openIndex === idx ? -1 : idx);
  };

  return (
    <section id={data.id} className="faq-accordion">
      {/* Header */}
      <div className="faq-accordion__header">
        <h2 className="faq-accordion__heading">{data.heading}</h2>
        {data.subtitle && (
          <p className="faq-accordion__subtitle">{data.subtitle}</p>
        )}
      </div>

      {/* Accordion items */}
      <div className="faq-accordion__items">
        {data.items.map((item, idx) => (
          <div
            key={idx}
            className={`faq-item ${openIndex === idx ? 'faq-item--open' : ''}`}
          >
            <button
              className="faq-item__trigger"
              onClick={() => toggleItem(idx)}
            >
              <span className="faq-item__question">{item.question}</span>
              <span className="faq-item__chevron">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                  <polyline points="6 9 12 15 18 9"></polyline>
                </svg>
              </span>
            </button>

            <div className="faq-item__answer">{item.answer}</div>
          </div>
        ))}
      </div>

      {/* Footer CTA callout */}
      {data.footerCta && (
        <div className="faq__footer">
          <h3 className="faq__footer-heading">
            {data.footerCta.heading}
          </h3>
          <p className="faq__footer-body">{data.footerCta.body}</p>
          <Button
            label={data.footerCta.cta.label}
            href={data.footerCta.cta.href}
            style={data.footerCta.cta.style}
          />
        </div>
      )}
    </section>
  );
};

export default FaqAccordion;
