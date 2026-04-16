import { useState, useEffect } from 'react';
import contentData from './data/content.json';
import Navigation from './components/layout/Navigation';
import HomePage from './components/pages/HomePage';
import Footer from './components/layout/Footer';
import './styles/Global.css';

function App() {
  const [pageData, setPageData] = useState(contentData);

  useEffect(() => {
    // Attempt to fetch global site data from API
    const fetchSiteData = async () => {
      try {
        const apiUrl = import.meta.env.VITE_API_URL || 'http://localhost:8000';
        const response = await fetch(`${apiUrl}/api/pages/homepage/`, {
          headers: { 'Content-Type': 'application/json' },
        });

        if (response.ok) {
          const data = await response.json();
          // Update with API data for navigation and footer if available
          setPageData(prev => ({
            ...prev,
            navigation: data.navigation || prev.navigation,
            footer: data.footer || prev.footer,
          }));
        }
      } catch (err) {
        console.log('Using local content data (API not available)');
      }
    };

    fetchSiteData();
  }, []);

  return (
    <>
      {/* Fixed navigation at top */}
      <Navigation data={pageData.navigation} />

      {/* Main content - all sections */}
      <HomePage />

      {/* Footer */}
      <Footer footerData={pageData.footer} />
    </>
  );
}

export default App;
