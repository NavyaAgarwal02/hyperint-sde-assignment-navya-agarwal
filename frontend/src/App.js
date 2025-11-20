import React from 'react';
import ReviewsTable from './components/ReviewsTable';

function App() {
  return (
    <div style={{ maxWidth: 900, margin: '40px auto', fontFamily: 'Arial, sans-serif' }}>
      <h1>Product Reviews (WhatsApp)</h1>
      <p>Fetched from the backend API.</p>
      <ReviewsTable />
    </div>
  );
}

export default App;
