import React from 'react';
import Button from '../common/Button';
import '../../styles/sections/SplitFeature.css';

/**
 * SplitFeature Component
 * Reusable for: Retreat, Family, Escape, Place sections
 * Layout: text + image split, with subfeatures, stats, or location pairs
 */
const SplitFeature = ({ data }) => {
  if (!data) return null;

  const {
    id,
    background,
    tag,
    heading,
    subtitle,
    body,
    subFeatures,
    stats,
    ctas,
    image,
    imagePosition = 'right',
    locations,
    listItems
  } = data;

  const bgClass =
    background === 'blue'
      ? 'split-feature--blue'
      : background === 'light-blue'
        ? 'split-feature--light-blue'
        : 'split-feature--white';

  const isImageLeft = imagePosition === 'left';

  return (
    <section className={`split-feature ${bgClass}`} id={id}>
      <div className="split-feature__container">
        {/* TEXT COLUMN (left by default, can be right if image is left) */}
        <div
          className={`split-feature__text ${isImageLeft ? 'split-feature__text--right' : 'split-feature__text--left'}`}
        >
          {tag && <span className="split-feature__tag">{tag}</span>}
          <h2 className="split-feature__heading">{heading}</h2>

          {subtitle && <p className="split-feature__subtitle">{subtitle}</p>}
          {body && <p className="split-feature__body">{body}</p>}

          {/* Sub-features (for Retreat section) */}
          {subFeatures && (
            <div className="split-feature__subfeatures">
              {subFeatures.map((feature, idx) => (
                <div key={idx} className="split-feature__subfeature">
                  {feature.icon && (
                    <div className="split-feature__subfeature-icon">
                      {renderIcon(feature.icon)}
                    </div>
                  )}
                  <div>
                    <h4 className="split-feature__subfeature-label">
                      {feature.label}
                    </h4>
                    <p className="split-feature__subfeature-desc">
                      {feature.description}
                    </p>
                  </div>
                </div>
              ))}
            </div>
          )}

          {/* Stats (for Family section) */}
          {stats && (
            <div className="split-feature__stats">
              {stats.map((stat, idx) => (
                <div key={idx} className="split-feature__stat">
                  <div className="split-feature__stat-value">
                    {stat.value}
                  </div>
                  <div className="split-feature__stat-label">
                    {stat.label}
                  </div>
                </div>
              ))}
            </div>
          )}

          {/* Location pairs (for Place/Newburgh section) */}
          {locations && (
            <div className="split-feature__locations">
              {locations.map((location, idx) => (
                <div key={idx} className="split-feature__location">
                  <h4 className="split-feature__location-name">
                    {location.name}
                  </h4>
                  <p className="split-feature__location-address">
                    {location.address}
                  </p>
                  <a href={location.linkHref} className="split-feature__location-link">
                    {location.linkLabel} →
                  </a>
                </div>
              ))}
            </div>
          )}

          {/* Divider list items (for Escape section) */}
          {listItems && (
            <div className="split-feature__list">
              {listItems.map((item, idx) => (
                <div key={idx} className="split-feature__list-item">
                  <h4 className="split-feature__list-heading">
                    {item.heading}
                  </h4>
                  <p className="split-feature__list-body">{item.body}</p>
                </div>
              ))}
            </div>
          )}

          {/* CTA buttons */}
          {ctas && ctas.length > 0 && (
            <div className="split-feature__ctas">
              {ctas.map((cta, idx) => (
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

        {/* IMAGE COLUMN */}
        {image && (
          <div
            className={`split-feature__image ${isImageLeft ? 'split-feature__image--left' : 'split-feature__image--right'}`}
          >
            <img
              src={image.src}
              alt={image.alt}
              loading="lazy"
              className="split-feature__img"
            />
          </div>
        )}
      </div>
    </section>
  );
};

/**
 * Helper to render inline SVG icons
 */
function renderIcon(iconName) {
  const icons = {
    'hot-tub': (
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
        <rect x="2" y="6" width="20" height="10" rx="2" />
        <path d="M5 12v2M8 12v2M11 12v2M14 12v2M17 12v2M20 12v2" />
      </svg>
    ),
    garden: (
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
        <rect x="3" y="8" width="18" height="10" />
        <line x1="7" y1="8" x2="7" y2="18" />
        <line x1="12" y1="8" x2="12" y2="18" />
        <line x1="17" y1="8" x2="17" y2="18" />
      </svg>
    ),
    kitchen: (
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
        <path d="M3 9l1-1h16l1 1" />
        <rect x="3" y="9" width="18" height="12" rx="1" />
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
}

export default SplitFeature;
