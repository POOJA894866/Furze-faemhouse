import { useState, useEffect } from 'react';

// ── Configuration ────────────────────────────────────────────────
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';
const API_ENDPOINT = `${API_BASE_URL}/api/homepage/`;

/**
 * useHomePageData
 *
 * Fetches homepage content from the Wagtail API.
 * The API already returns data in the shape the frontend expects,
 * so no heavy transformation is required.
 *
 * Falls back to local content.json if the API is unreachable.
 */
export const useHomePageData = () => {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        console.log('[useHomePageData] fetching from:', API_ENDPOINT);

        const response = await fetch(API_ENDPOINT, {
          method: 'GET',
          headers: { 'Content-Type': 'application/json' },
        });

        if (!response.ok) {
          throw new Error(`API responded with status ${response.status}`);
        }

        const apiData = await response.json();
        console.log('[useHomePageData] API response received:', apiData);

        // The API already returns { sections: [...] }
        // Build the shape our components expect
        const shaped = {
          sections: apiData.sections || [],
          navigation: null,
          footer: null,
        };

        // If the API returned no sections, use the fallback
        if (!shaped.sections || !shaped.sections.length) {
          console.warn('[useHomePageData] API returned 0 sections, using fallback');
          throw new Error('API returned 0 sections');
        }

        console.log('[useHomePageData] Success! Data loaded from Wagtail API');
        setData(shaped);
        setError(null);
      } catch (err) {
        console.warn('[useHomePageData] API unavailable or empty, falling back to content.json. Reason:', err.message);

        try {
          const localModule = await import('../data/content.json');
          const local = localModule.default;

          // Normalise the content.json sections (remove _comment fields)
          const sections = (local.sections || []).filter(
            (s) => !s._comment || typeof s.type === 'string'
          );

          setData({
            sections,
            navigation: local.navigation,
            footer: local.footer,
          });
          setError(null);
        } catch (localErr) {
          console.error('[useHomePageData] fallback also failed:', localErr);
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

export default useHomePageData;
