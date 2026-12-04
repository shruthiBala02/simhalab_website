import { useState, useEffect } from 'react'
import api from '../utils/api'
import { getUploadUrl } from '../App'

export default function Gallery() {
  const [categories, setCategories] = useState([])
  const [images, setImages] = useState([])
  const [activeCategory, setActiveCategory] = useState('all')
  const [lightbox, setLightbox] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    Promise.all([
      api.get('/public/gallery-categories').then(res => setCategories(res.data || [])).catch(() => {}),
      api.get('/public/gallery').then(res => setImages(res.data || [])).catch(() => {}),
    ]).finally(() => setLoading(false))
  }, [])

  const filtered = activeCategory === 'all'
    ? images
    : images.filter(img => img.category === activeCategory || img.category_id === activeCategory)

  const resolveImg = (img) => getUploadUrl(img.image_path || img.image_url || img.url)

  if (loading) return <div className="section container"><p>Loading...</p></div>

  return (
    <section className="section">
      <div className="container">
        <h1 className="section-title">Gallery</h1>

        <div className="deadlines-tabs" style={{ justifyContent: 'center', marginBottom: '2rem' }}>
          <button
            type="button"
            className={`deadlines-tab ${activeCategory === 'all' ? 'active' : ''}`}
            onClick={() => setActiveCategory('all')}
          >
            All
          </button>
          {categories.map(cat => (
            <button
              type="button"
              key={cat.id || cat.name}
              className={`deadlines-tab ${activeCategory === (cat.id || cat.name) ? 'active' : ''}`}
              onClick={() => setActiveCategory(cat.id || cat.name)}
            >
              {cat.name || cat.title}
            </button>
          ))}
        </div>

        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(270px, 1fr))', gap: '1.25rem' }}>
          {filtered.map(img => (
            <div
              key={img.id}
              style={{
                position: 'relative', cursor: 'pointer', borderRadius: '12px', overflow: 'hidden',
                border: '1px solid var(--color-border)', background: 'var(--color-surface)',
              }}
              onClick={() => setLightbox(img)}
            >
              <img
                src={resolveImg(img)}
                alt={img.alt_text || img.caption || img.event_name || 'Gallery photo'}
                style={{ width: '100%', height: '220px', objectFit: 'cover', objectPosition: 'center 25%', display: 'block' }}
              />
              <div
                style={{
                  position: 'absolute', inset: 0,
                  background: 'rgba(10, 10, 28, 0.72)', color: '#fff',
                  display: 'flex', flexDirection: 'column', justifyContent: 'center', alignItems: 'center',
                  opacity: 0, transition: 'opacity 0.25s',
                  padding: '1rem', textAlign: 'center',
                }}
                onMouseEnter={e => e.currentTarget.style.opacity = 1}
                onMouseLeave={e => e.currentTarget.style.opacity = 0}
              >
                <p style={{ fontWeight: 700, fontSize: '0.95rem' }}>{img.event_name || img.caption || img.title}</p>
                {img.caption && img.event_name && (
                  <p style={{ fontSize: '0.82rem', marginTop: '0.35rem', opacity: 0.9 }}>{img.caption}</p>
                )}
                {img.date_taken && <p style={{ fontSize: '0.78rem', marginTop: '0.35rem', opacity: 0.75 }}>{img.date_taken}</p>}
              </div>
            </div>
          ))}
        </div>

        {filtered.length === 0 && (
          <p style={{ textAlign: 'center', color: 'var(--color-text-secondary)', padding: '2rem 0' }}>
            No images found.
          </p>
        )}

        {/* Lightbox */}
        {lightbox && (
          <div
            style={{
              position: 'fixed', inset: 0, background: 'rgba(0,0,0,0.9)',
              display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center',
              zIndex: 9999, cursor: 'pointer', padding: '1.5rem',
            }}
            onClick={() => setLightbox(null)}
          >
            <button
              type="button"
              onClick={() => setLightbox(null)}
              style={{
                position: 'absolute', top: '20px', right: '24px',
                background: 'none', border: 'none', color: '#fff', fontSize: '2rem', cursor: 'pointer',
              }}
              aria-label="Close"
            >
              &times;
            </button>
            <img
              src={resolveImg(lightbox)}
              alt={lightbox.alt_text || lightbox.caption || lightbox.event_name || 'Gallery photo'}
              style={{ maxWidth: '90vw', maxHeight: '78vh', objectFit: 'contain', borderRadius: '8px' }}
              onClick={e => e.stopPropagation()}
            />
            <div style={{ marginTop: '1rem', color: '#fff', textAlign: 'center', maxWidth: '720px' }}>
              <p style={{ fontWeight: 700, fontSize: '1rem' }}>{lightbox.event_name || lightbox.title}</p>
              {lightbox.caption && <p style={{ fontSize: '0.9rem', marginTop: '0.25rem', opacity: 0.9 }}>{lightbox.caption}</p>}
              {lightbox.date_taken && <p style={{ fontSize: '0.82rem', marginTop: '0.25rem', opacity: 0.7 }}>{lightbox.date_taken}</p>}
            </div>
          </div>
        )}
      </div>
    </section>
  )
}
