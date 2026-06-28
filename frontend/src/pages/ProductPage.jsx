import { useEffect, useState } from 'react';
import { fetchProducts } from '../api';

function ProductPage() {
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchProducts()
      .then((data) => setProducts(data))
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false));
  }, []);

  return (
    <section className="page">
      <h1>Products</h1>
      <p>Browse products by category, price, and rating.</p>
      {loading && <p>Loading products...</p>}
      {error && <p className="error">{error}</p>}
      <div className="product-grid">
        {products.map((product) => (
          <article key={product.id} className="card">
            <h2>{product.title}</h2>
            <p>{product.description}</p>
            <p>
              <strong>${product.price}</strong>
            </p>
            <p>Stock: {product.stock}</p>
          </article>
        ))}
      </div>
    </section>
  );
}

export default ProductPage;
