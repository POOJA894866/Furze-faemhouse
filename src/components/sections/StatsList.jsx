import React from 'react';
import Button from '../common/Button';
import '../../styles/sections/StatsList.css';

/**
 * StatsList Component
 * Section 10 - Details: blue bg with 3 outlined stat boxes
 */
const StatsList = ({ data }) => {
  if (!data || !data.stats) return null;

  return (
    <section id={data.id} className="stats-list">
      {/* Header */}
      <div className="stats-list__header">
        {data.tag && <span className="stats-list__tag">{data.tag}</span>}
        <h2 className="stats-list__heading">{data.heading}</h2>
        {data.subtitle && (
          <p className="stats-list__subtitle">{data.subtitle}</p>
        )}
      </div>

      {/* Stats grid - 3 columns */}
      <div className="stats-list__grid">
        {data.stats.map((stat, idx) => (
          <div key={idx} className="stat-box">
            <div className="stat-box__value">{stat.value}</div>
            <h3 className="stat-box__label">{stat.label}</h3>
            <p className="stat-box__description">{stat.description}</p>
          </div>
        ))}
      </div>

      {/* Footer CTA */}
      {data.cta && (
        <div className="stats-list__footer">
          <Button
            label={data.cta.label}
            href={data.cta.href}
            style={data.cta.style}
          />
        </div>
      )}
    </section>
  );
};

export default StatsList;
