import React from 'react';
import '../../styles/Button.css';

/**
 * Button Component - Flexible button renderer supporting all button styles from content.json
 * 
 * Props:
 *   - label: string (button text)
 *   - href: string (link destination)
 *   - style: string (button modifier: primary, primary-blue, outline-dark, outline-white, text-arrow, text-arrow-white)
 *   - size: string (optional: 'sm' for small)
 *   - className: string (additional CSS classes)
 *   - onClick: function (optional: if provided, renders as button instead of anchor)
 */
const Button = ({ 
  label, 
  href = '#', 
  style = 'outline-dark', 
  size = '', 
  className = '',
  onClick = null 
}) => {
  // Map content.json style values to CSS class names
  const styleMap = {
    'primary': 'nav-book',
    'primary-blue': 'btn--primary-blue',
    'outline-dark': 'btn--outline-dark',
    'outline-white': 'btn--outline-white',
    'text-arrow': 'btn--text-arrow',
    'text-arrow-white': 'btn--text-arrow-white'
  };

  const baseClass = styleMap[style] || styleMap['outline-dark'];
  const sizeClass = size === 'sm' ? 'btn--sm' : '';
  
  // Combine classes - handle text-arrow-white (doesn't use .btn base)
  let classes = '';
  if (style === 'text-arrow-white') {
    classes = `${baseClass} ${sizeClass} ${className}`.trim();
  } else if (style === 'primary') {
    classes = `${baseClass} ${sizeClass} ${className}`.trim();
  } else {
    classes = `btn ${baseClass} ${sizeClass} ${className}`.trim();
  }

  // If onClick provided, render as button element
  if (onClick) {
    return (
      <button className={classes} onClick={onClick}>
        {label}
      </button>
    );
  }

  // Otherwise render as anchor link
  return (
    <a href={href} className={classes}>
      {label}
    </a>
  );
};

export default Button;
