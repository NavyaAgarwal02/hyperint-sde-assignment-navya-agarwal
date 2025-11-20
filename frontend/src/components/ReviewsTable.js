import React, { useEffect, useState } from 'react';

// Utility to assign a color for each product dynamically
const productColors = {};
const getProductColor = (product) => {
  if (!productColors[product]) {
    const colors = ['#FFB74D', '#4DB6AC', '#7986CB', '#F06292', '#AED581', '#BA68C8'];
    productColors[product] = colors[Math.floor(Math.random() * colors.length)];
  }
  return productColors[product];
};

export default function ReviewsTable() {
  const [reviews, setReviews] = useState([]);
  const [filteredReviews, setFilteredReviews] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [searchQuery, setSearchQuery] = useState('');

  const API_BASE = process.env.REACT_APP_API_BASE || 'http://127.0.0.1:3000';

  useEffect(() => {
    async function fetchReviews() {
      setLoading(true);
      try {
        const res = await fetch(`${API_BASE}/api/reviews`);
        if (!res.ok) throw new Error(`Network response not ok: ${res.status}`);
        const data = await res.json();
        setReviews(data.reviews || []);
        setFilteredReviews(data.reviews || []);
      } catch (err) {
        setError(err.message || 'Failed to fetch reviews');
      } finally {
        setLoading(false);
      }
    }

    fetchReviews();
  }, [API_BASE]);

  useEffect(() => {
    const query = searchQuery.toLowerCase();
    setFilteredReviews(
      reviews.filter(r =>
        r.product_name.toLowerCase().includes(query) ||
        r.user_name.toLowerCase().includes(query) ||
        r.product_review.toLowerCase().includes(query)
      )
    );
  }, [searchQuery, reviews]);

  if (loading) return <div style={{ padding: '20px', fontSize: '16px' }}>Loading reviews...</div>;
  if (error) return <div style={{ padding: '20px', color: 'red' }}>Error: {error}</div>;

  return (
    <div style={{ padding: '20px', fontFamily: "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif" }}>
      <input
        type="text"
        placeholder="Search by product, user, or review..."
        value={searchQuery}
        onChange={(e) => setSearchQuery(e.target.value)}
        style={{
          width: '100%',
          padding: '10px 12px',
          marginBottom: '20px',
          borderRadius: '8px',
          border: '1px solid #ccc',
          fontSize: '14px',
        }}
      />

      <div style={{
        display: 'grid',
        gridTemplateColumns: 'repeat(auto-fill, minmax(300px, 1fr))',
        gap: '20px',
      }}>
        {filteredReviews.length === 0 ? (
          <div style={{ gridColumn: '1 / -1', textAlign: 'center', fontStyle: 'italic', color: '#555' }}>
            No reviews found.
          </div>
        ) : (
          filteredReviews.map(r => (
            <div key={r.id} style={{
              backgroundColor: 'white',
              borderRadius: '12px',
              boxShadow: '0 4px 12px rgba(0,0,0,0.1)',
              padding: '16px',
              display: 'flex',
              flexDirection: 'column',
              transition: 'transform 0.2s',
            }}
              onMouseEnter={e => e.currentTarget.style.transform = 'translateY(-5px)'}
              onMouseLeave={e => e.currentTarget.style.transform = 'translateY(0)'}
            >
              <span style={{
                backgroundColor: getProductColor(r.product_name),
                color: 'white',
                padding: '4px 10px',
                borderRadius: '20px',
                fontSize: '12px',
                fontWeight: 'bold',
                alignSelf: 'flex-start',
                marginBottom: '8px',
              }}>{r.product_name}</span>

              <p style={{ margin: '0 0 8px 0', fontWeight: '600', color: '#2E7D32' }}>{r.user_name}</p>
              <p style={{ margin: '0 0 12px 0', fontSize: '15px', color: '#333' }}>{r.product_review}</p>

              <span style={{ marginTop: 'auto', fontSize: '12px', color: '#888' }}>
                {new Date(r.created_at).toLocaleString()}
              </span>
            </div>
          ))
        )}
      </div>
    </div>
  );
}
