import { useEffect, useState } from 'react';
import { fetchHealth } from '../api';

function HomePage() {
  const [status, setStatus] = useState('loading');

  useEffect(() => {
    fetchHealth()
      .then((data) => setStatus(data?.status || 'unavailable'))
      .catch(() => setStatus('unavailable'));
  }, []);

  return (
    <section className="page">
      <h1>Welcome to Elvan</h1>
      <p>Discover curated products with a seamless shopping experience.</p>
      <div className="hero-card">
        <h2>Featured Products</h2>
        <p>Modern essentials for everyday living.</p>
      </div>
      <div className="status-card">
        <strong>Backend status:</strong> {status}
      </div>
    </section>
  );
}

export default HomePage;
