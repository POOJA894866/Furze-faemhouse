import React, { useState } from 'react';
import '../../styles/sections/Newsletter.css';

/**
 * Newsletter Component
 * Section 15 - Email signup form with disclaimer
 */
const Newsletter = ({ data }) => {
  if (!data) return null;

  const [email, setEmail] = useState('');
  const [submitted, setSubmitted] = useState(false);

  const handleSubmit = (e) => {
    e.preventDefault();
    // TODO: Wire this to your email marketing service (Mailchimp, ConvertKit, etc.)
    console.log('Newsletter signup:', email);
    setSubmitted(true);
    setTimeout(() => {
      setEmail('');
      setSubmitted(false);
    }, 3000);
  };

  return (
    <section id={data.id} className="newsletter">
      <div className="newsletter__container">
        {/* Heading - supports multi-line via \n */}
        <h2 className="newsletter__heading">
          {data.heading.split('\n').map((line, idx) => (
            <React.Fragment key={idx}>
              {line}
              {idx < data.heading.split('\n').length - 1 && <br />}
            </React.Fragment>
          ))}
        </h2>

        {/* Subtitle */}
        {data.subtitle && (
          <p className="newsletter__subtitle">{data.subtitle}</p>
        )}

        {/* Email form */}
        <form className="newsletter__form" onSubmit={handleSubmit}>
          <input
            type="email"
            className="newsletter__input"
            placeholder={data.inputPlaceholder}
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            required
          />
          <button type="submit" className="newsletter__button">
            {data.submitLabel}
          </button>
        </form>

        {/* Success message */}
        {submitted && (
          <div className="newsletter__success">
            Thanks for signing up! Check your email.
          </div>
        )}

        {/* Disclaimer */}
        {data.disclaimer && (
          <p className="newsletter__disclaimer">{data.disclaimer}</p>
        )}
      </div>
    </section>
  );
};

export default Newsletter;
