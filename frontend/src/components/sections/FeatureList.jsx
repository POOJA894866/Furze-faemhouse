import React from "react";
import "../../styles/sections/FeatureList.css";

const FeatureList = ({ items }) => {
  if (!items || items.length === 0) return null;

  return (
    <section className="feature-list">
      {items.map((item) => (
        <div key={item.id} className="feature-card">
          <img src={item.image.src} alt={item.image.alt} />
          <h3>{item.heading}</h3>
          <p>{item.body}</p>
          <div className="feature-ctas">
            {item.ctas.map((cta, index) => (
              <a key={index} href={cta.href} className={`btn ${cta.style}`}>
                {cta.label}
              </a>
            ))}
          </div>
        </div>
      ))}
    </section>
  );
};

export default FeatureList;
