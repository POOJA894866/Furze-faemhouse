import React from 'react';
import Navigation from './components/layout/Navigation';
import Hero from './components/sections/Hero';
import FeatureList from './components/sections/FeatureList';
import Footer from './components/layout/Footer';
import contentData from './reference/content.json'; // Path to your JSON
import './styles/Global.css';
import './App.css';

/**
 * MAIN APP COMPONENT
 * Actions: Orchestrates all 16 sections of the Furze Farmhouse site.
 */
function App() {
  // Find the specific section data from our JSON
  const heroData = contentData.sections.find(s => s.type === 'hero');
  const featuresData = contentData.sections.find(s => s.type === 'feature-list');

  return (
    <div className="app-container">
      <Navigation data={contentData.navigation} />
      
      <main>
        <Hero data={heroData} />
        <FeatureList data={featuresData} />
        {/* Additional sections 3-15 will be added here */}
      </main>

      <Footer data={contentData.footer} />
    </div>
  );
}

export default App;