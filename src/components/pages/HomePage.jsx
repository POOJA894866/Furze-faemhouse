import React, { useMemo } from 'react';
import useHomePageData from '../../hooks/useHomePageData';
import contentData from '../../data/content.json';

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
 * HomePage Component
 * Fetches content from Wagtail backend API and renders all sections in order
 * Maps section types to their corresponding React components
 */
const HomePage = () => {
  const { data, loading, error } = useHomePageData();

  // Map section types to components
  const sectionComponents = useMemo(() => ({
    'hero': Hero,
    'feature-list': FeatureList,
    'split-feature-bg': SplitFeature,
    'steps-grid': StepsGrid,
    'amenities-grid': AmenitiesGrid,
    'cards-grid': CardsGrid,
    'hosting-split': HostingSplit,
    'stats-grid': StatsList,
    'faq-accordion': FaqAccordion,
    'cta-hero': CtaHero,
    'contact-split': ContactSplit,
    'newsletter': Newsletter,
  }), []);

  // Show loading state
  if (loading) {
    return <main className="loading"><div>Loading page content...</div></main>;
  }

  // Show error state but still render with fallback
  if (error) {
    console.warn('Failed to load from API, using fallback content:', error);
  }

  // Use fetched data or fall back to local content
  const pageData = data || contentData;

  if (!pageData || !pageData.sections) {
    return <div>Error: Unable to load page content</div>;
  }

  return (
    <main>
      {pageData.sections.map((section, idx) => {
        const SectionComponent = sectionComponents[section.type];

        if (!SectionComponent) {
          console.warn(`Unknown section type: ${section.type}`);
          return null;
        }

        return (
          <SectionComponent key={`${section.id}-${idx}`} data={section} />
        );
      })}
    </main>
  );
};

export default HomePage;
