import { useState, useEffect } from 'react';

// Configuration
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';
const API_ENDPOINT = `${API_BASE_URL}/api/homepage/`;

/**
 * Custom hook to fetch homepage data from Wagtail backend
 * Falls back to local JSON if API is unavailable
 */
export const useHomePageData = () => {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        console.log('Fetching homepage from:', API_ENDPOINT);
        const response = await fetch(API_ENDPOINT, {
          method: 'GET',
          headers: {
            'Content-Type': 'application/json',
          },
        });

        if (!response.ok) {
          throw new Error(`API request failed with status ${response.status}`);
        }

        const apiData = await response.json();
        console.log('Homepage data received:', apiData);

        // Transform Wagtail API response to match frontend content.json structure
        const transformedData = transformWagtailData(apiData);
        setData(transformedData);
        setError(null);
      } catch (err) {
        console.error('Error fetching from API:', err);
        console.log('Falling back to local content.json');

        // Fall back to local JSON
        try {
          const localData = await import('../../data/content.json');
          setData(localData.default);
          setError(null);
        } catch (localErr) {
          console.error('Error loading local content:', localErr);
          setError(localErr);
        }
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  return { data, loading, error };
};

/**
 * Transform Wagtail StreamField blocks to frontend section format
 */
const transformWagtailData = (apiData) => {
  if (!apiData || !apiData.body) {
    return null;
  }

  // Map Wagtail block types to frontend section types
  const blockTypeMap = {
    'hero': 'hero',
    'feature_list': 'feature-list',
    'image_section': 'image-section',
    'rolling_gallery': 'rolling-gallery',
    'split_feature': 'split-feature-bg',
    'steps_grid': 'steps-grid',
    'amenities_grid': 'amenities-grid',
    'cards_grid': 'cards-grid',
    'hosting_split': 'hosting-split',
    'stats_list': 'stats-grid',
    'faq_accordion': 'faq-accordion',
    'cta_hero': 'cta-hero',
    'contact_split': 'contact-split',
    'newsletter': 'newsletter',
  };

  const sections = apiData.body.map((block, idx) => ({
    ...block.data,
    type: blockTypeMap[block.type] || block.type,
    id: `section-${idx}`,
  }));

  return {
    site: apiData.site || { name: 'Furze Farmhouse', logo: { alt: 'Furze Farmhouse', src: '/assets/logo.png' } },
    navigation: apiData.navigation || { links: [], cta: {} },
    sections,
    footer: apiData.footer || {},
  };
};

export default useHomePageData;
