import { useState, useEffect, useMemo } from 'react'
import { Link } from 'react-router-dom'
import api from '../utils/api'
import SimhaLogo from '../components/SimhaLogo'
import { getUploadUrl } from '../App'

const CATEGORY_META = {
  ml: { label: 'ML & AI', badgeClass: 'deadline-badge-ml' },
  security: { label: 'Security', badgeClass: 'deadline-badge-security' },
  hardware: { label: 'Hardware & VLSI', badgeClass: 'deadline-badge-hardware' },
  industry: { label: 'Industry / Fellowships', badgeClass: 'deadline-badge-industry' },
}

function parseExtraImages(raw) {
  if (!raw) return []
  if (Array.isArray(raw)) return raw.filter(Boolean)
  try {
    const parsed = JSON.parse(raw)
    return Array.isArray(parsed) ? parsed.filter(Boolean) : []
  } catch {
    return []
  }
}

function getAllNewsImages(item) {
  const imgs = []
  if (item.image_path) imgs.push(item.image_path)
  for (const extra of parseExtraImages(item.extra_images_json)) {
    if (!imgs.includes(extra)) imgs.push(extra)
  }
  return imgs
}

function getDaysRemaining(isoDate) {
  if (!isoDate) return null
  const target = new Date(`${isoDate}T23:59:59Z`)
  if (Number.isNaN(target.getTime())) return null
  const now = new Date()
  const diffMs = target.getTime() - now.getTime()
  return Math.ceil(diffMs / (1000 * 60 * 60 * 24))
}

function isUpcoming2027Deadline(d) {
  if (!d) return false
  if (d.deadline_date) {
    if (!d.deadline_date.startsWith('2027-')) return false
    const days = getDaysRemaining(d.deadline_date)
    if (days !== null && days < 0) return false
  }
  return true
}

export default function Home() {
  const [settings, setSettings] = useState({})
  const [about, setAbout] = useState(null)
  const [news, setNews] = useState([])
  const [deadlines, setDeadlines] = useState([])
  const [openings, setOpenings] = useState([])
  const [loading, setLoading] = useState(true)

  // News scroller & modal state
  const [scrollerPaused, setScrollerPaused] = useState(false)
  const [activeNewsModal, setActiveNewsModal] = useState(null)

  // Deadlines filters
  const [selectedCategory, setSelectedCategory] = useState('all')
  const [workshopsOnly, setWorkshopsOnly] = useState(false)
  const [deadlineSearch, setDeadlineSearch] = useState('')

  useEffect(() => {
    Promise.all([
      api.get('/public/site-settings').then(r => setSettings(r.data)).catch(() => {}),
      api.get('/public/lab-head').then(r => setAbout(r.data)).catch(() => {}),
      api.get('/public/news?per_page=12').then(r => setNews(r.data.items || r.data || [])).catch(() => {}),
      api.get('/public/deadlines').then(r => setDeadlines(r.data || [])).catch(() => {}),
      api.get('/public/openings').then(r => setOpenings(r.data || [])).catch(() => {}),
    ]).finally(() => setLoading(false))
  }, [])

  const showAbout = settings.show_about !== '0'
  const showNews = settings.show_news !== '0'
  const showDeadlines = settings.show_deadlines !== '0'
  const showOpenings = settings.show_openings !== '0'
  const groupPhoto = settings.group_photo_path
    ? getUploadUrl(settings.group_photo_path)
    : getUploadUrl('/uploads/carousel/lab_group_photo.jpeg')

  // Build visual scroller slides — expand extra images so all uploaded workshop photos appear in the top scroller
  const scrollerSlides = useMemo(() => {
    const slides = []
    for (const item of news) {
      const images = getAllNewsImages(item)
      if (images.length === 0) {
        slides.push({
          key: `news-${item.id}-0`,
          item,
          image: null,
          badge: item.source_name || 'Lab News',
          title: item.title,
          subtitle: item.summary || item.published_date,
        })
      } else {
        images.forEach((imgPath, idx) => {
          slides.push({
            key: `news-${item.id}-${idx}`,
            item,
            image: imgPath,
            badge:
              images.length > 1
                ? `${item.source_name || 'Lab News'} · Photo ${idx + 1}/${images.length}`
                : item.source_name || 'Lab News',
            title: item.title,
            subtitle: item.summary || item.published_date,
          })
        })
      }
    }
    return slides
  }, [news])

  // Ensure smooth seamless looping even with a small number of slides
  const repeatedSlides = useMemo(() => {
    if (scrollerSlides.length === 0) return []
    const minBase = scrollerSlides.length < 4 ? [...scrollerSlides, ...scrollerSlides] : scrollerSlides
    return [...minBase, ...minBase]
  }, [scrollerSlides])

  // Strictly upcoming 2027 deadlines
  const activeDeadlines2027 = useMemo(
    () => deadlines.filter(isUpcoming2027Deadline),
    [deadlines]
  )

  const filteredDeadlines = useMemo(() => {
    const q = deadlineSearch.trim().toLowerCase()
    return activeDeadlines2027.filter(d => {
      if (selectedCategory !== 'all' && d.category !== selectedCategory) return false
      if (workshopsOnly && !d.is_workshop_only && !(d.workshop_info || '').toLowerCase().includes('workshop')) {
        return false
      }
      if (q) {
        const hay = `${d.name} ${d.rank || ''} ${d.deadline_display || ''} ${d.workshop_info || ''} ${d.location || ''}`.toLowerCase()
        if (!hay.includes(q)) return false
      }
      return true
    })
  }, [activeDeadlines2027, selectedCategory, workshopsOnly, deadlineSearch])

  const categoryCounts = useMemo(() => {
    const counts = { all: activeDeadlines2027.length, ml: 0, security: 0, hardware: 0, industry: 0 }
    for (const d of activeDeadlines2027) {
      if (counts[d.category] !== undefined) counts[d.category] += 1
    }
    return counts
  }, [activeDeadlines2027])

  if (loading) return <div className="section container"><p>Loading...</p></div>

  return (
    <>
      {/* Top Auto-Scrolling News Panel */}
      {showNews && repeatedSlides.length > 0 && (
        <section className="news-scroller-wrapper" aria-label="Latest Lab News">
          <div className="container">
            <div className="news-scroller-header">
              <span className="news-scroller-badge">
                <span className="news-scroller-pulse" />
                Latest News &amp; Acceptances
              </span>
              <div className="news-scroller-controls">
                <button
                  type="button"
                  className="news-scroller-btn"
                  onClick={() => setScrollerPaused(p => !p)}
                >
                  {scrollerPaused ? '▶ Resume' : '❚❚ Pause'}
                </button>
              </div>
            </div>
          </div>

          <div className="news-scroller-viewport">
            <div className={`news-scroller-track ${scrollerPaused ? 'paused' : ''}`}>
              {repeatedSlides.map((slide, idx) => (
                <button
                  key={`${slide.key}-${idx}`}
                  type="button"
                  className="news-ticker-card"
                  onClick={() => setActiveNewsModal(slide.item)}
                >
                  {slide.image ? (
                    <img
                      src={getUploadUrl(slide.image)}
                      alt={slide.title}
                      className="news-ticker-thumb"
                    />
                  ) : (
                    <div className="news-ticker-emblem">
                      <span className="news-ticker-emblem-top">Accepted</span>
                      <span className="news-ticker-emblem-main">
                        {slide.item.source_name?.split('·')[0]?.trim() || 'News'}
                      </span>
                    </div>
                  )}
                  <div className="news-ticker-body">
                    <span className="news-ticker-tag">{slide.badge}</span>
                    <span className="news-ticker-title">{slide.title}</span>
                    <span className="news-ticker-sub">{slide.subtitle}</span>
                  </div>
                </button>
              ))}
            </div>
          </div>
        </section>
      )}

      {/* Split Hero: Lab Identity + Framed Group Photo */}
      <section className="home-hero">
        <div className="container">
          <div className="home-hero-grid">
            <div className="home-hero-text">
              <SimhaLogo variant="full" style={{ height: '145px', width: 'auto', maxWidth: '100%' }} />
              <p className="home-hero-subtitle">
                Wadhwani School of Data Science and AI (WSAI) · IIT Madras
              </p>
              <div className="home-hero-pills">
                <span className="deadline-badge deadline-badge-ml">Machine Learning</span>
                <span className="deadline-badge deadline-badge-security">Hardware &amp; AI Security</span>
                <span className="deadline-badge deadline-badge-hardware">AI for VLSI &amp; SoC</span>
                <span className="deadline-badge deadline-badge-industry">Scientific ML / PINNs</span>
              </div>
              <div className="home-hero-actions">
                <Link to="/projects" className="btn btn-primary">Explore Projects →</Link>
                <Link to="/research" className="btn btn-outline">Research Areas</Link>
                <a href="#deadlines" className="btn btn-outline">2027 Deadlines ↓</a>
              </div>
            </div>

            <div className="home-hero-photo-card">
              <img
                src={groupPhoto}
                alt="SIMHA Lab Group Photo"
                className="home-hero-photo"
              />
              <div className="home-hero-photo-caption">
                SIMHA Lab Team · IIT Madras
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* About the Lab */}
      {showAbout && about && (
        <section className="section section-alt">
          <div className="container">
            <h2 className="section-title">About the Lab</h2>
            <div className="lab-head-section">
              {about.photo_path && (
                <div style={{ textAlign: 'center', flexShrink: 0 }}>
                  <img
                    src={getUploadUrl(about.photo_path)}
                    alt={about.name || 'Lab Head'}
                    className="lab-head-photo"
                  />
                  {about.name && <p className="lab-head-name" style={{ marginTop: '0.85rem' }}>{about.name}</p>}
                  {about.title && (
                    <p className="lab-head-title" style={{ maxWidth: '250px', margin: '0.2rem auto 0' }}>
                      {about.title}
                    </p>
                  )}
                </div>
              )}
              <div
                className="lab-head-content"
                dangerouslySetInnerHTML={{ __html: about.message_html }}
              />
            </div>
          </div>
        </section>
      )}

      {/* Important 2027 Conference & Workshop Deadlines */}
      {showDeadlines && activeDeadlines2027.length > 0 && (
        <section className="section" id="deadlines">
          <div className="container">
            <h2 className="section-title">Important 2027 Conference &amp; Workshop Deadlines</h2>
            <p style={{ color: 'var(--color-text-secondary)', marginTop: '-1.25rem', marginBottom: '1.5rem', maxWidth: '780px' }}>
              Upcoming 2027 submission deadlines for top A/A* venues, workshops, and fellowships across Machine Learning, Security, and Hardware Architecture.
            </p>

            <div className="deadlines-toolbar">
              <div className="deadlines-tabs">
                {[
                  { key: 'all', label: `All (${categoryCounts.all})` },
                  { key: 'ml', label: `ML & AI (${categoryCounts.ml})` },
                  { key: 'security', label: `Security (${categoryCounts.security})` },
                  { key: 'hardware', label: `Hardware & VLSI (${categoryCounts.hardware})` },
                  { key: 'industry', label: `Industry / Fellowships (${categoryCounts.industry})` },
                ].map(tab => (
                  <button
                    key={tab.key}
                    type="button"
                    className={`deadlines-tab ${selectedCategory === tab.key ? 'active' : ''}`}
                    onClick={() => setSelectedCategory(tab.key)}
                  >
                    {tab.label}
                  </button>
                ))}
                <button
                  type="button"
                  className={`deadlines-tab ${workshopsOnly ? 'active' : ''}`}
                  onClick={() => setWorkshopsOnly(w => !w)}
                >
                  Workshops Only
                </button>
              </div>

              <input
                type="search"
                className="deadlines-search"
                placeholder="Search ICML, MICRO, CCS..."
                value={deadlineSearch}
                onChange={e => setDeadlineSearch(e.target.value)}
                aria-label="Search 2027 deadlines"
              />
            </div>

            <div className="deadlines-table-wrap">
              <table className="deadlines-table">
                <thead>
                  <tr>
                    <th>Conference / Venue</th>
                    <th>Domain</th>
                    <th>2027 Submission Deadline</th>
                    <th>Workshops &amp; Tracks</th>
                    <th>Conference Dates &amp; Location</th>
                    <th>Official Site</th>
                  </tr>
                </thead>
                <tbody>
                  {filteredDeadlines.length === 0 ? (
                    <tr>
                      <td colSpan={6} style={{ textAlign: 'center', padding: '2rem', color: 'var(--color-text-secondary)' }}>
                        No matching 2027 deadlines found.
                      </td>
                    </tr>
                  ) : (
                    filteredDeadlines.map(item => {
                      const cat = CATEGORY_META[item.category] || { label: item.category, badgeClass: '' }
                      const daysLeft = getDaysRemaining(item.deadline_date)
                      const isApproximate = (item.deadline_display || '').includes('~') || (item.deadline_display || '').includes('TBD')
                      return (
                        <tr key={item.id}>
                          <td>
                            <div style={{ fontWeight: 700, marginBottom: '0.3rem' }}>{item.name}</div>
                            <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.35rem' }}>
                              {item.rank && (
                                <span className="deadline-badge deadline-badge-rank">{item.rank}</span>
                              )}
                              {item.is_workshop_only && (
                                <span className="deadline-badge deadline-badge-workshop">Workshop</span>
                              )}
                            </div>
                          </td>
                          <td>
                            <span className={`deadline-badge ${cat.badgeClass}`}>{cat.label}</span>
                          </td>
                          <td>
                            <div style={{ fontWeight: 600 }}>{item.deadline_display}</div>
                            {daysLeft !== null && daysLeft >= 0 && !isApproximate && (
                              <span className="deadline-countdown">
                                {daysLeft === 0 ? 'Due today' : `${daysLeft} days left`}
                              </span>
                            )}
                          </td>
                          <td style={{ color: 'var(--color-text-secondary)' }}>
                            {item.workshop_info || '—'}
                          </td>
                          <td>
                            <div>{item.conference_dates || 'TBD'}</div>
                            {item.location && (
                              <div style={{ fontSize: '0.8rem', color: 'var(--color-text-secondary)' }}>
                                {item.location}
                              </div>
                            )}
                          </td>
                          <td>
                            <a
                              href={item.website_url}
                              target="_blank"
                              rel="noopener noreferrer"
                              className="deadline-link-btn"
                            >
                              Official Site ↗
                            </a>
                          </td>
                        </tr>
                      )
                    })
                  )}
                </tbody>
              </table>
            </div>
          </div>
        </section>
      )}

      {/* Recent News */}
      {showNews && news.length > 0 && (
        <section className="section section-alt" id="news">
          <div className="container">
            <h2 className="section-title">Recent News</h2>
            <div className="card-grid">
              {news.map(item => {
                const allImages = getAllNewsImages(item)
                return (
                  <div className="card" key={item.id}>
                    {allImages.length > 0 ? (
                      <img
                        src={getUploadUrl(allImages[0])}
                        alt={item.title}
                        className="card-image"
                        style={{ cursor: 'pointer' }}
                        onClick={() => setActiveNewsModal(item)}
                      />
                    ) : (
                      <div
                        className="news-card-banner"
                        style={{ cursor: 'pointer' }}
                        onClick={() => setActiveNewsModal(item)}
                      >
                        <span style={{ fontSize: '0.72rem', fontWeight: 700, letterSpacing: '0.08em', textTransform: 'uppercase', opacity: 0.85 }}>
                          Paper Accepted
                        </span>
                        <span style={{ fontSize: '1.15rem', fontWeight: 800, marginTop: '0.35rem', lineHeight: 1.3 }}>
                          {item.source_name || item.title}
                        </span>
                      </div>
                    )}
                    <div className="card-body">
                      <h3 style={{ fontSize: '1.05rem' }}>{item.title}</h3>
                      <p className="card-date">{item.published_date}</p>
                      {item.source_name && <p className="card-source">{item.source_name}</p>}
                      {item.summary && (
                        <p className="card-text" style={{ fontSize: '0.88rem', marginTop: '0.5rem' }}>
                          {item.summary}
                        </p>
                      )}
                      {allImages.length > 1 && (
                        <div className="news-card-thumbs">
                          {allImages.map((img, i) => (
                            <img
                              key={img}
                              src={getUploadUrl(img)}
                              alt={`${item.title} photo ${i + 1}`}
                              onClick={() => setActiveNewsModal(item)}
                            />
                          ))}
                        </div>
                      )}
                      <div style={{ display: 'flex', gap: '1rem', alignItems: 'center', marginTop: '0.85rem', flexWrap: 'wrap' }}>
                        <button
                          type="button"
                          onClick={() => setActiveNewsModal(item)}
                          style={{
                            background: 'none', border: 'none', padding: 0, cursor: 'pointer',
                            fontSize: '0.85rem', color: 'var(--color-secondary)', fontWeight: 600,
                          }}
                        >
                          View details →
                        </button>
                        {item.source_url && item.source_url !== 'https://example.com' && (
                          <a
                            href={item.source_url}
                            target="_blank"
                            rel="noopener noreferrer"
                            style={{ fontSize: '0.85rem', color: 'var(--color-primary)', fontWeight: 600 }}
                          >
                            External link ↗
                          </a>
                        )}
                      </div>
                    </div>
                  </div>
                )
              })}
            </div>
          </div>
        </section>
      )}

      {/* Openings */}
      {showOpenings && openings.length > 0 && (
        <section className="section">
          <div className="container">
            <h2 className="section-title">Openings</h2>
            <div style={{ display: 'flex', flexDirection: 'column', gap: '1.25rem' }}>
              {openings.map(opening => (
                <div
                  key={opening.id}
                  style={{
                    background: 'var(--color-surface)', border: '1px solid var(--color-border)',
                    borderRadius: '12px', padding: '1.5rem',
                  }}
                >
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', flexWrap: 'wrap', gap: '0.5rem' }}>
                    <h3 style={{ fontSize: '1.1rem', color: 'var(--color-text)' }}>{opening.position_title}</h3>
                    <span style={{
                      background: 'var(--color-primary)', color: 'var(--color-primary-contrast)',
                      padding: '0.2rem 0.75rem', borderRadius: '20px',
                      fontSize: '0.75rem', fontWeight: 700, textTransform: 'uppercase',
                    }}>
                      {opening.position_type}
                    </span>
                  </div>
                  {opening.description_html && (
                    <div
                      style={{ marginTop: '0.75rem', color: 'var(--color-text-secondary)', fontSize: '0.9rem', lineHeight: 1.7 }}
                      dangerouslySetInnerHTML={{ __html: opening.description_html }}
                    />
                  )}
                  <div style={{ marginTop: '1rem', display: 'flex', gap: '1.5rem', flexWrap: 'wrap', alignItems: 'center' }}>
                    {opening.deadline && (
                      <span style={{ fontSize: '0.85rem', color: 'var(--color-text-secondary)' }}>
                        Deadline: <strong>{opening.deadline}</strong>
                      </span>
                    )}
                    {opening.apply_url && (
                      <a href={opening.apply_url} target="_blank" rel="noopener noreferrer"
                         className="btn btn-primary" style={{ padding: '0.45rem 1.25rem', fontSize: '0.85rem' }}>
                        Apply / Contact →
                      </a>
                    )}
                  </div>
                </div>
              ))}
            </div>
          </div>
        </section>
      )}

      {/* News Lightbox / Details Modal */}
      {activeNewsModal && (
        <div
          className="news-modal-backdrop"
          onClick={() => setActiveNewsModal(null)}
          role="dialog"
          aria-modal="true"
        >
          <div className="news-modal" onClick={e => e.stopPropagation()}>
            <button
              type="button"
              className="news-modal-close"
              onClick={() => setActiveNewsModal(null)}
              aria-label="Close"
            >
              ✕
            </button>
            {activeNewsModal.source_name && (
              <p className="card-source" style={{ marginTop: 0, marginBottom: '0.4rem' }}>
                {activeNewsModal.source_name}
              </p>
            )}
            <h2 style={{ fontSize: '1.4rem', lineHeight: 1.3, paddingRight: '2.5rem' }}>
              {activeNewsModal.title}
            </h2>
            <p className="card-date" style={{ marginTop: '0.35rem' }}>
              {activeNewsModal.published_date}
            </p>

            {getAllNewsImages(activeNewsModal).length > 0 && (
              <div className="news-modal-gallery">
                {getAllNewsImages(activeNewsModal).map((img, i) => (
                  <img
                    key={img}
                    src={getUploadUrl(img)}
                    alt={`${activeNewsModal.title} photo ${i + 1}`}
                  />
                ))}
              </div>
            )}

            {activeNewsModal.content_html ? (
              <div
                style={{ fontSize: '0.98rem', lineHeight: 1.75, color: 'var(--color-text)' }}
                dangerouslySetInnerHTML={{ __html: activeNewsModal.content_html }}
              />
            ) : (
              <p style={{ fontSize: '0.98rem', lineHeight: 1.75, color: 'var(--color-text)' }}>
                {activeNewsModal.summary}
              </p>
            )}

            {activeNewsModal.source_url && activeNewsModal.source_url !== 'https://example.com' && (
              <div style={{ marginTop: '1.25rem' }}>
                <a
                  href={activeNewsModal.source_url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="btn btn-primary"
                  style={{ padding: '0.55rem 1.25rem', fontSize: '0.88rem' }}
                >
                  Open Official Link ↗
                </a>
              </div>
            )}
          </div>
        </div>
      )}
    </>
  )
}
