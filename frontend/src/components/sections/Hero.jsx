import React from "react";
import Button from "../common/Button";
import "../../styles/sections/Hero.css";

/**
 * Hero Component – Section 1
 *
 * The background image source comes from `data.image.src`.
 * When served from Wagtail the src is an absolute URL like
 * http://localhost:8000/media/images/…
 * When falling back to content.json the src is a relative
 * assets/… path served by Vite from the public folder.
 */
const Hero = ({ data }) => {
  if (!data) return null;

  const { heading, body, ctas, image } = data;
  const imgSrc = image?.src || null;

  return (
    <section className="hero" id={data.id}>

      {/* Fallback gradient background (shows while image loads or if none) */}
      <div className="hero__image-fallback" />

      {/* Background image — src is dynamic (Wagtail URL or local asset) */}
      {imgSrc && (
        <img
          src={imgSrc}
          alt={image?.alt || "Furze Farmhouse"}
          className="hero__image"
          loading="eager"
        />
      )}

      {/* Dark overlay */}
      <div className="hero__overlay" />

      {/* Content */}
      <div className="hero__content">
        <h1 className="hero__heading">{heading}</h1>
        <p className="hero__body">{body}</p>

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