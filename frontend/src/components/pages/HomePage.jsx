import React, { useMemo } from 'react';
import { useHomePageData } from '../../hooks/useHomePageData';

// Section components
import Hero from '../sections/Hero';
import FeatureList from '../sections/FeatureList';
import SplitFeature from '../sections/SplitFeature';
import StepsGrid from '../sections/StepsGrid';
import AmenitiesGrid from '../sections/AmenitiesGrid';
import CardsGrid from '../sections/CardsGrid';
import HostingSplit from '../sections/HostingSplit';
import StatsList from '../sections/StatsList';
import FaqAccordion from '../sections/FaqAccordion';
import CtaHero from '../sections/CtaHero';
import ContactSplit from '../sections/ContactSplit';
import Newsletter from '../sections/Newsletter';

/**
 * Map the section `type` field returned by the API (or content.json)
 * to the corresponding React component.
 */
const SECTION_COMPONENTS = {
  'hero': Hero,
  'feature-list': FeatureList,
  'split-feature-bg': SplitFeature,   // retreat (imagePosition=right) & family (imagePosition=left)
  'steps-grid': StepsGrid,
  'amenities-grid': AmenitiesGrid,
  'cards-grid': CardsGrid,
  'hosting-split': HostingSplit,
  'escape-split': SplitFeature,        // reuses SplitFeature with listItems
  'stats-grid': StatsList,
  'place-split': SplitFeature,         // reuses SplitFeature with locations
  'faq-accordion': FaqAccordion,
  'cta-hero': CtaHero,
  'contact-split': ContactSplit,
  'newsletter': Newsletter,
};

/**
 * HomePage
 *
 * Fetches content from the Wagtail API (with automatic fallback to
 * the local content.json if the API is unreachable) then renders
 * each section using its corresponding component.
 */
const HomePage = () => {
  const { data, loading, error } = useHomePageData();

  if (loading) {
    return (
      <main className="homepage-loading">
        <div className="homepage-loading__spinner" aria-label="Loading content…" />
      </main>
    );
  }

  if (error || !data || !data.sections) {
    return (
      <main className="homepage-error">
        <p>Unable to load page content. Please try again later.</p>
      </main>
    );
  }

  return (
    <main>
      {data.sections.map((section, idx) => {
        const SectionComponent = SECTION_COMPONENTS[section.type];

        if (!SectionComponent) {
          console.warn(`[HomePage] Unknown section type: "${section.type}"`);
          return null;
        }

        return (
          <SectionComponent
            key={section.id || `section-${idx}`}
            data={section}
          />
        );
      })}
    </main>
  );
};

export default HomePage;
