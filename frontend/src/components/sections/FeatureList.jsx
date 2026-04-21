import React from "react";
// Build: 2024-04-21-01
import Button from "../common/Button";
import "../../styles/sections/FeatureList.css";

/**
 * FeatureList Component – Section 2
 * 
 * Renders a list of alternating content rows (image on one side, text on the other).
 * Receives the entire section object as `data`.
 */
const FeatureList = ({ data }) => {
  const items = data?.items || [];
  if (items.length === 0) return null;

  return (
    <section className="feature-list" id={data.id}>
      {items.map((item, index) => {
        return (
          <article key={item.id || index} className="feature-row">
            {/* Image side (Column 1) */}
            <div className="feature-row__image-wrapper">
              {item.image?.src ? (
                <img
                  src={item.image.src}
                  alt={item.image.alt || item.heading}
                  className="feature-row__image"
                />
              ) : (
                <div className="feature-row__image-wrapper--error">
                  Featured Image
                </div>
              )}
            </div>

            {/* Content side (Column 2) */}
            <div className="feature-row__content">
              {item.tag && <span className="feature-row__tag">{item.tag}</span>}
              <h2 className="feature-row__heading">{item.heading}</h2>
              <p className="feature-row__body">{item.body}</p>

              {item.ctas && item.ctas.length > 0 && (
                <div className="feature-row__ctas">
                  {item.ctas.map((cta, ctaIndex) => (
                    <Button
                      key={ctaIndex}
                      label={cta.label}
                      href={cta.href}
                      style={cta.style}
                    />
                  ))}
                </div>
              )}
            </div>
          </article>
        );
      })}
    </section>
  );
};

export default FeatureList;
