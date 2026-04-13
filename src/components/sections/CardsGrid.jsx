import React from 'react';
import Button from '../common/Button';
import '../../styles/sections/CardsGrid.css';

/**
 * CardsGrid Component
 * Section 7 - Activities: 3-column image cards on white background
 */
const CardsGrid = ({ data }) => {
  if (!data || !data.cards) return null;

  return (
    <section id={data.id} className="cards-grid">
      {/* Header */}
      <div className="cards-grid__header">
        {data.tag && <span className="cards-grid__tag">{data.tag}</span>}
        <h2 className="cards-grid__heading">{data.heading}</h2>
        {data.subtitle && (
          <p className="cards-grid__subtitle">{data.subtitle}</p>
        )}
      </div>

      {/* Cards grid - 3 columns */}
      <div className="cards-grid__items">
        {data.cards.map((card, idx) => (
          <article key={idx} className="card-item">
            <div className="card-item__image-wrapper">
              {card.image && (
                <img
                  src={card.image.src}
                  alt={card.image.alt}
                  className="card-item__image"
                  loading="lazy"
                />
              )}
            </div>
            <div className="card-item__content">
              <h3 className="card-item__heading">{card.heading}</h3>
              <p className="card-item__body">{card.body}</p>
            </div>
          </article>
        ))}
      </div>

      {/* Footer CTA */}
      {data.footerCta && (
        <div className="cards-grid__footer">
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

export default CardsGrid;
