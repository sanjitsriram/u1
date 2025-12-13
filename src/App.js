import React from 'react';
import { HashRouter as Router, Routes, Route } from 'react-router-dom';
import Header from './components/Header';
import Home from './pages/Home';
import Scanner from './components/Scanner';
import Sensors from './pages/Sensors';
import Working from './pages/Working';
import Contact from './pages/Contact';
import Output from './pages/Output';
import './App.css';

function App() {
  return (
    <Router>
      <div className="App">
        <Header />
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/scan" element={<Scanner />} />
          <Route path="/sensors" element={<Sensors />} />
          <Route path="/working" element={<Working />} />
          <Route path="/contact" element={<Contact />} />
          <Route path="/output" element={<Output />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;
