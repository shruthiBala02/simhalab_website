# SIMHA Lab Website

Official website for **SIMHA Lab (Secure Intelligent Models and Hardware Architecture)** at the **Wadhwani School of Data Science and AI (WSAI), IIT Madras**.

Our lab works at the intersection of **Machine Learning, Hardware/VLSI Design, and Security** — including AI for VLSI & SoC verification, hardware/AI security, AI for law, and physics-informed neural networks.

## What's Inside

- **Home** — Auto-scrolling latest news & paper acceptances, lab overview, upcoming **2027 A/A\* conference & workshop deadlines**, and lab openings
- **People** — Faculty, scholars, fellows, staff, and interns
- **Research & Projects** — Core research areas, active projects with diagrams/GIFs, and publications
- **Blog, Resources, Gallery & Contact** — Lab updates, pathways to join IITM, photos, and contact info
- **Admin Dashboard (`/admin`)** — Easy web panel to edit content, upload photos, and manage deadlines

---

## Prerequisites

Make sure you have:
- **Python 3.11+** (or Conda)
- **Node.js 18+** (comes with `npm`)

---

## How to Run Locally

Open **two terminals** inside the `simhalab_website` folder.

### Terminal 1 — Start the Backend (API + Database)

```bash
cd backend
pip install -r requirements.txt
python seed.py
uvicorn app.main:app --reload --port 8000
```

*(Using Conda? Run `conda env create -f environment.yml && conda activate simha-website` once before `cd backend`.)*

### Terminal 2 — Start the Frontend (Website)

```bash
cd frontend
npm install
npm run dev
```

---

## Open the Website

- **Website:** http://localhost:5173
- **Admin Panel:** http://localhost:5173/admin
  - Local dev login: `admin@simha.iitm.ac.in` / `admin123`
- **API Docs:** http://localhost:8000/api/docs

---

## Run with Docker (Optional)

If you prefer Docker instead of installing Python & Node:

```bash
docker-compose up --build
```

Then open http://localhost.
