import contentData from './data/content.json';
import Navigation from './components/layout/Navigation';
import HomePage from './components/pages/HomePage';
import Footer from './components/layout/Footer';
import './styles/Global.css';

function App() {
  return (
    <>
      {/* Fixed navigation at top */}
      <Navigation data={contentData.navigation} />

      {/* Main content - all sections */}
      <HomePage />

      {/* Footer */}
      <Footer footerData={contentData.footer} />
    </>
  );
}

export default App;
