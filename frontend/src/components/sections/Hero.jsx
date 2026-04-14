import React from "react";
import Button from "../common/Button";
import "../../styles/sections/Hero.css";
import heroImg from "../../assets/hero.png"; // ✅ import from assets

/**
 * Hero Component
 * Full viewport background image with overlay, centered headline, body, and CTAs
 */
const Hero = ({ data }) => {
  if (!data) return null;

  const { heading, body, ctas, image } = data;

  return (
    <section className="hero" id={data.id}>
      
      {/* Fallback background */}
      <div className="hero__image-fallback"></div>

      {/* Background image */}
      <img
        src={heroImg} // 
        alt={image?.alt || "Hero Image"}
        className="hero__image"
        loading="eager"
      />

      {/* Overlay */}
      <div className="hero__overlay"></div>

      {/* Content */}
      <div className="hero__content">
        <h1 className="hero__heading">{heading}</h1>
        <p className="hero__body">{body}</p>

        {/* CTA Buttons */}
        {ctas && ctas.length > 0 && (
          <div className="hero__ctas">
            {ctas.map((cta, index) => (
              <Button
                key={index}
                label={cta.label}
                href={cta.href}
                style={cta.style}
              />
            ))}
          </div>
        )}
      </div>

    </section>
  );
};

export default Hero;