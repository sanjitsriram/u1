import React from 'react';
import { Link } from 'react-router-dom';

const Header = () => {
  return (
    <header className="header">
      <Link to="/" className="logo" role="banner">INTELLIFRESH</Link>
      <nav className="nav-menu" aria-label="Main Navigation">
        <Link to="/" className="nav-item">HOME</Link>
        <Link to="/scan" className="nav-item">SCAN</Link>
        <Link to="/sensors" className="nav-item">SENSORS</Link>
        <Link to="/working" className="nav-item">WORKING</Link>
        <Link to="/contact" className="nav-item">CONTACT</Link>
      </nav>
    </header>
  );
};

export default Header;
