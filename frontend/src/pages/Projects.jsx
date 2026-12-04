import { useState, useEffect, useMemo } from 'react'
import api from '../utils/api'
import { getUploadUrl } from '../App'

const STATUS_FILTERS = ['All', 'Ongoing', 'Completed']

function safeJsonParse(raw, fallback = []) {
  if (!raw) return fallback
  if (Array.isArray(raw)) return raw
  try {
    const parsed = JSON.parse(raw)
    return Array.isArray(parsed) ? parsed : fallback
  } catch {
    return fallback
  }
}

function getAllProjectImages(project) {
  const imgs = []
  if (project.image_path) imgs.push(project.image_path)
  for (const extra of safeJsonParse(project.extra_images_json, [])) {
    if (extra && !imgs.includes(extra)) imgs.push(extra)
  }
  return imgs
}

function getProjectFields(project) {
  if (project.tags && project.tags.length > 0) return project.tags
  if (project.fields_text) {
    return project.fields_text.split(',').map(s => s.trim()).filter(Boolean)
  }
  return []
}

export default function Projects() {
  const [projects, setProjects] = useState([])
  const [statusFilter, setStatusFilter] = useState('All')
  const [fieldFilter, setFieldFilter] = useState('All')
  const [loading, setLoading] = useState(true)
  const [selectedProject, setSelectedProject] = useState(null)
  const [lightboxImage, setLightboxImage] = useState(null)

  useEffect(() => {
    api.get('/public/projects')
      .then(res => setProjects(res.data || []))
      .catch(() => setProjects([]))
      .finally(() => setLoading(false))
  }, [])

  const allFields = useMemo(() => {
    const set = new Set()
    projects.forEach(p => getProjectFields(p).forEach(f => set.add(f)))
    return ['All', ...Array.from(set)]
  }, [projects])

  const filtered = useMemo(() => {
    return projects.filter(p => {
      if (statusFilter !== 'All' && p.status?.toLowerCase() !== statusFilter.toLowerCase()) {
        return false
      }
      if (fieldFilter !== 'All') {
        const fields = getProjectFields(p)
        if (!fields.includes(fieldFilter)) return false
      }
      return true
    })
  }, [projects, statusFilter, fieldFilter])

  if (loading) return <div className="section container"><p>Loading...</p></div>

  return (
    <section className="section">
      <div className="container">
        <h1 className="section-title">Projects</h1>
        <p style={{ color: 'var(--color-text-secondary)', marginTop: '-1.25rem', marginBottom: '2rem', maxWidth: '760px' }}>
          Active research projects at SIMHA Lab spanning AI for VLSI &amp; SoC Verification, Hardware &amp; AI Security, and Physics-Informed Machine Learning.
        </p>

        {/* Filters */}
        <div className="deadlines-toolbar" style={{ marginBottom: '2rem' }}>
          <div className="deadlines-tabs">
            {STATUS_FILTERS.map(f => (
              <button
                key={f}
                type="button"
                className={`deadlines-tab ${statusFilter === f ? 'active' : ''}`}
                onClick={() => setStatusFilter(f)}
              >
                {f}
              </button>
            ))}
          </div>

          {allFields.length > 2 && (
            <div className="deadlines-tabs">
              {allFields.map(field => (
                <button
                  key={field}
                  type="button"
                  className={`deadlines-tab ${fieldFilter === field ? 'active' : ''}`}
                  onClick={() => setFieldFilter(field)}
                >
                  {field}
                </button>
              ))}
            </div>
          )}
        </div>

        {/* Project Cards */}
        <div className="card-grid">
          {filtered.map(project => {
            const images = getAllProjectImages(project)
            const fields = getProjectFields(project)
            return (
              <div
                className="card"
                key={project.id}
                style={{ display: 'flex', flexDirection: 'column' }}
              >
                {images.length > 0 && (
                  <div
                    style={{ position: 'relative', cursor: 'pointer', background: 'var(--color-section-alt)' }}
                    onClick={() => setSelectedProject(project)}
                  >
                    <img
                      src={getUploadUrl(images[0])}
                      alt={project.title}
                      style={{ width: '100%', height: '210px', objectFit: 'cover', display: 'block' }}
                    />
                    {images.length > 1 && (
                      <span style={{
                        position: 'absolute', bottom: '10px', right: '10px',
                        background: 'rgba(15, 15, 35, 0.82)', color: '#fff',
                        padding: '0.22rem 0.6rem', borderRadius: '999px',
                        fontSize: '0.72rem', fontWeight: 700,
                      }}>
                        +{images.length - 1} more visuals
                      </span>
                    )}
                  </div>
                )}

                <div className="card-body" style={{ display: 'flex', flexDirection: 'column', flex: 1 }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: '0.5rem', marginBottom: '0.5rem', flexWrap: 'wrap' }}>
                    <span className="deadline-badge deadline-badge-rank" style={{ textTransform: 'uppercase' }}>
                      {project.status || 'ongoing'}
                    </span>
                    {project.research_area_title && (
                      <span style={{ fontSize: '0.75rem', fontWeight: 600, color: 'var(--color-secondary)' }}>
                        {project.research_area_title}
                      </span>
                    )}
                  </div>

                  <h3 style={{ fontSize: '1.12rem', lineHeight: 1.35, marginBottom: '0.4rem' }}>
                    {project.title}
                  </h3>

                  {project.people_text && (
                    <p style={{ fontSize: '0.82rem', color: 'var(--color-secondary)', fontWeight: 600, marginBottom: '0.55rem' }}>
                      Team: {project.people_text}
                    </p>
                  )}

                  {project.summary && (
                    <p className="card-text" style={{ fontSize: '0.88rem', lineHeight: 1.6, marginTop: 0 }}>
                      {project.summary.length > 190 ? project.summary.slice(0, 190) + '…' : project.summary}
                    </p>
                  )}

                  {fields.length > 0 && (
                    <div style={{ display: 'flex', gap: '0.4rem', flexWrap: 'wrap', marginTop: '0.85rem' }}>
                      {fields.map((tag, idx) => (
                        <span key={idx} className="deadline-badge deadline-badge-ml">
                          {tag}
                        </span>
                      ))}
                    </div>
                  )}

                  {project.papers_talks && (
                    <p style={{ fontSize: '0.8rem', color: 'var(--color-text-secondary)', marginTop: '0.75rem', fontStyle: 'italic' }}>
                      ★ {project.papers_talks}
                    </p>
                  )}

                  <div style={{ marginTop: 'auto', paddingTop: '1rem' }}>
                    <button
                      type="button"
                      className="btn btn-primary"
                      style={{ padding: '0.45rem 1rem', fontSize: '0.84rem' }}
                      onClick={() => setSelectedProject(project)}
                    >
                      Explore Project →
                    </button>
                  </div>
                </div>
              </div>
            )
          })}
        </div>

        {filtered.length === 0 && (
          <p style={{ textAlign: 'center', color: 'var(--color-text-secondary)', padding: '2rem 0' }}>
            No projects found matching your filter.
          </p>
        )}
      </div>

      {/* Project Detail Modal */}
      {selectedProject && (
        <div
          className="news-modal-backdrop"
          onClick={() => setSelectedProject(null)}
          role="dialog"
          aria-modal="true"
        >
          <div className="news-modal" style={{ maxWidth: '880px' }} onClick={e => e.stopPropagation()}>
            <button
              type="button"
              className="news-modal-close"
              onClick={() => setSelectedProject(null)}
              aria-label="Close"
            >
              ✕
            </button>

            <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap', marginBottom: '0.6rem' }}>
              <span className="deadline-badge deadline-badge-rank" style={{ textTransform: 'uppercase' }}>
                {selectedProject.status || 'ongoing'}
              </span>
              {getProjectFields(selectedProject).map((tag, idx) => (
                <span key={idx} className="deadline-badge deadline-badge-ml">{tag}</span>
              ))}
            </div>

            <h2 style={{ fontSize: '1.5rem', lineHeight: 1.3, paddingRight: '2.5rem' }}>
              {selectedProject.title}
            </h2>

            {selectedProject.people_text && (
              <p style={{ fontSize: '0.9rem', color: 'var(--color-secondary)', fontWeight: 600, marginTop: '0.4rem' }}>
                People Involved: {selectedProject.people_text}
              </p>
            )}

            {/* Overview */}
            {selectedProject.summary && (
              <div style={{ marginTop: '1.25rem' }}>
                <h3 style={{ fontSize: '1rem', marginBottom: '0.4rem', color: 'var(--color-primary)' }}>Overview</h3>
                <p style={{ fontSize: '0.94rem', lineHeight: 1.75, color: 'var(--color-text)' }}>
                  {selectedProject.summary}
                </p>
              </div>
            )}

            {/* Real-World Problem */}
            {selectedProject.problem_statement && (
              <div style={{ marginTop: '1.15rem' }}>
                <h3 style={{ fontSize: '1rem', marginBottom: '0.4rem', color: 'var(--color-primary)' }}>
                  Real-World Problem Addressed
                </h3>
                <p style={{ fontSize: '0.94rem', lineHeight: 1.75, color: 'var(--color-text-secondary)' }}>
                  {selectedProject.problem_statement}
                </p>
              </div>
            )}

            {/* Technical Details */}
            {selectedProject.description_html && (
              <div style={{ marginTop: '1.15rem' }}>
                <h3 style={{ fontSize: '1rem', marginBottom: '0.4rem', color: 'var(--color-primary)' }}>
                  Methodology &amp; Details
                </h3>
                <div
                  className="card-text"
                  style={{ fontSize: '0.94rem', lineHeight: 1.75, color: 'var(--color-text)' }}
                  dangerouslySetInnerHTML={{ __html: selectedProject.description_html }}
                />
              </div>
            )}

            {/* Papers & Talks */}
            {selectedProject.papers_talks && (
              <div style={{ marginTop: '1.15rem' }}>
                <h3 style={{ fontSize: '1rem', marginBottom: '0.4rem', color: 'var(--color-primary)' }}>
                  Publications, Talks &amp; Workshops
                </h3>
                <p style={{ fontSize: '0.94rem', lineHeight: 1.7, color: 'var(--color-text)' }}>
                  {selectedProject.papers_talks}
                </p>
              </div>
            )}

            {/* Research Direction */}
            {selectedProject.research_direction && (
              <div style={{ marginTop: '1.15rem' }}>
                <h3 style={{ fontSize: '1rem', marginBottom: '0.4rem', color: 'var(--color-primary)' }}>
                  Current Direction &amp; Next Steps
                </h3>
                <p style={{ fontSize: '0.94rem', lineHeight: 1.7, color: 'var(--color-text-secondary)' }}>
                  {selectedProject.research_direction}
                </p>
              </div>
            )}

            {/* Visuals Gallery */}
            {getAllProjectImages(selectedProject).length > 0 && (
              <div style={{ marginTop: '1.35rem' }}>
                <h3 style={{ fontSize: '1rem', marginBottom: '0.6rem', color: 'var(--color-primary)' }}>
                  Diagrams, Results &amp; Outputs (Click to Enlarge)
                </h3>
                <div className="news-modal-gallery">
                  {getAllProjectImages(selectedProject).map((img, i) => (
                    <img
                      key={img}
                      src={getUploadUrl(img)}
                      alt={`${selectedProject.title} figure ${i + 1}`}
                      style={{ objectFit: 'contain', background: '#fff', cursor: 'zoom-in', height: '220px' }}
                      onClick={() => setLightboxImage(getUploadUrl(img))}
                    />
                  ))}
                </div>
              </div>
            )}

            {/* Related Links */}
            {safeJsonParse(selectedProject.links_json, []).length > 0 && (
              <div style={{ marginTop: '1.25rem' }}>
                <h3 style={{ fontSize: '1rem', marginBottom: '0.5rem', color: 'var(--color-primary)' }}>
                  Related References &amp; Links
                </h3>
                <ul style={{ paddingLeft: '1.25rem', lineHeight: 1.9 }}>
                  {safeJsonParse(selectedProject.links_json, []).map((lnk, i) => (
                    <li key={i}>
                      <a
                        href={lnk.url}
                        target="_blank"
                        rel="noopener noreferrer"
                        style={{ color: 'var(--color-secondary)', fontWeight: 600 }}
                      >
                        {lnk.title || lnk.url} ↗
                      </a>
                    </li>
                  ))}
                </ul>
              </div>
            )}
          </div>
        </div>
      )}

      {/* Fullscreen Image Lightbox */}
      {lightboxImage && (
        <div
          className="news-modal-backdrop"
          style={{ zIndex: 1300 }}
          onClick={() => setLightboxImage(null)}
        >
          <img
            src={lightboxImage}
            alt="Enlarged project visual"
            style={{
              maxWidth: '92vw', maxHeight: '90vh', borderRadius: '10px',
              background: '#fff', boxShadow: '0 20px 60px rgba(0,0,0,0.6)',
            }}
            onClick={e => e.stopPropagation()}
          />
        </div>
      )}
    </section>
  )
}
