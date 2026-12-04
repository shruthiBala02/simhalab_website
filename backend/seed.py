"""Seed the database with dummy data for local development."""
import sys
import json
import shutil
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from app.database import engine, SessionLocal, Base
from app.models import *

LOREM_S = "Lorem ipsum dolor sit amet, consectetur adipiscing elit."
LOREM_M = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat."
LOREM_L = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum."
LOREM_XL = LOREM_L + " Curabitur pretium tincidunt lacus. Nulla gravida orci a odio. Nullam varius, turpis molestie dictum semper, metus arcu ullamcorper nibh, sit amet tempor eros felis id lorem. Pellentesque habitant morbi tristique senectus et netus et malesuada fames ac turpis egestas."

def p(text): return f"<p>{text}</p>"
def pp(t1, t2): return f"<p>{t1}</p><p>{t2}</p>"
def ppp(t1, t2, t3): return f"<p>{t1}</p><p>{t2}</p><p>{t3}</p>"
def jdumps(obj): return json.dumps(obj)

# Copy placeholder images to uploads
uploads_dir = Path("uploads")
uploads_dir.mkdir(exist_ok=True)
for subdir in ["carousel", "people", "research", "projects", "news", "events", "gallery",
               "blog", "sponsors", "testimonials", "downloads"]:
    (uploads_dir / subdir).mkdir(exist_ok=True)

assets_dir = Path(__file__).parent.parent / "assets"
carousel_ph = assets_dir / "carousel_placeholder.png"
user_ph = assets_dir / "user_placeholder.png"

for subdir in ["carousel", "news", "events", "gallery", "blog", "research", "projects"]:
    dest = uploads_dir / subdir / "placeholder.png"
    if not dest.exists() and carousel_ph.exists():
        shutil.copy(carousel_ph, dest)

for subdir in ["people", "testimonials", "sponsors"]:
    dest = uploads_dir / subdir / "placeholder.png"
    if not dest.exists() and user_ph.exists():
        shutil.copy(user_ph, dest)

# Copy real images from assets/news, assets/people, assets/projects
for folder in ["news", "people", "projects"]:
    src_folder = assets_dir / folder
    if src_folder.exists():
        for img_file in src_folder.iterdir():
            if img_file.is_file():
                shutil.copy(img_file, uploads_dir / folder / img_file.name)

# Copy real lab group photo & workshop photos for carousel and gallery
lab_group_src = assets_dir / "lab_group_photo.jpeg"
if lab_group_src.exists():
    shutil.copy(lab_group_src, uploads_dir / "carousel" / "lab_group_photo.jpeg")
    shutil.copy(lab_group_src, uploads_dir / "gallery" / "lab_group_photo.jpeg")
if (assets_dir / "news").exists():
    for img_file in (assets_dir / "news").iterdir():
        if img_file.is_file():
            shutil.copy(img_file, uploads_dir / "gallery" / img_file.name)

Base.metadata.create_all(bind=engine)
db = SessionLocal()

for table in reversed(Base.metadata.sorted_tables):
    db.execute(table.delete())
db.commit()

# --- Lab Head / About the Lab ---
lab_head = LabHeadMessage(
    name="Dr. Patanjali SLPSK",
    title="Assistant Professor, Dept. of Data Science and AI, WSAI, IIT Madras",
    photo_path="/uploads/people/patanjali_slpsk.jpg",
    message_html=ppp(
        "SIMHA Lab (Secure Intelligent Models and Hardware Architecture) is a research group "
        "at the Wadhwani School of Data Science and AI, IIT Madras. We work at the intersection "
        "of machine learning, hardware design, and security — building systems that are efficient, "
        "robust, and trustworthy.",
        "Our current focus areas include AI for VLSI design automation, AI-assisted legal reasoning, "
        "adversarial machine learning for cybersecurity, and physics-informed neural networks. "
        "We collaborate closely with industry partners and other research groups at IIT Madras.",
        "We welcome students and researchers who are passionate about pushing the boundaries of "
        "AI and hardware security. If you are interested in joining or collaborating, please reach out.",
    ),
)
db.add(lab_head)

# --- People ---
# Categories match People.jsx: faculty, postdoc, phd, postgraduate, undergraduate, postbacc, interns, staff, alumni
people_data = [
    # Faculty
    Person(
        name="Dr. Patanjali SLPSK",
        photo_path="/uploads/people/patanjali_slpsk.jpg",
        role="Lab Head",
        designation="Assistant Professor",
        department="Dept. of Data Science and AI, WSAI, IIT Madras",
        category="faculty",
        bio_html=p(
            "Assistant Professor at the Wadhwani School of Data Science and AI (WSAI), IIT Madras, "
            "leading SIMHA Lab (Secure Intelligent Models and Hardware Architecture)."
        ),
        research_interests='["AI 4 VLSI", "AI 4 Cybersecurity", "Hardware Security", "AI 4 Physics"]',
        email="patanjali@dsai.iitm.ac.in",
        display_order=1,
    ),
    # Post Graduate (MS / MTech Scholars)
    Person(
        name="S Shriprasad",
        photo_path="/uploads/people/shriprasad_s.jpg",
        role="MS Scholar",
        designation="MS by Research",
        department="Dept. of Data Science and AI",
        category="postgraduate",
        bio_html=p("MS by Research scholar at SIMHA Lab, Dept. of Data Science and AI, IIT Madras."),
        display_order=1,
    ),
    Person(
        name="B Shruthi",
        photo_path="/uploads/people/shruthi_b.jpg",
        role="MS Scholar",
        designation="MS by Research",
        department="Dept. of Data Science and AI",
        category="postgraduate",
        bio_html=p(
            "MS by Research scholar at SIMHA Lab working on Physics-Informed Neural Networks (AGNI) "
            "and model quantization (GrAda-STED)."
        ),
        research_interests='["PINNs", "AI 4 Physics", "Model Quantization"]',
        display_order=2,
    ),
    Person(
        name="Rathod Sanjaykumar Vasant",
        photo_path="/uploads/people/sanjaykumar_rathod.jpg",
        role="MS Scholar",
        designation="MS by Research",
        department="Dept. of Data Science and AI",
        category="postgraduate",
        bio_html=p("MS by Research scholar at SIMHA Lab working on AI for SoC Verification and VLSI."),
        research_interests='["AI 4 VLSI", "SoC Verification"]',
        display_order=3,
    ),
    Person(
        name="Mohit Mayank Chakraborty",
        photo_path="/uploads/people/mohit_chakraborty.jpg",
        role="MS Scholar",
        designation="MS by Research",
        department="Dept. of Data Science and AI",
        category="postgraduate",
        bio_html=p("MS by Research scholar at SIMHA Lab, Dept. of Data Science and AI, IIT Madras."),
        display_order=4,
    ),
    Person(
        name="Hari Kheshav S K",
        photo_path="/uploads/people/hari_kheshav.jpg",
        role="MS Scholar",
        designation="MS by Research",
        department="Dept. of Computer Science and Engineering",
        category="postgraduate",
        bio_html=p(
            "MS by Research scholar researching hardware security and bit-flip attacks & mitigations "
            "on Artificial Intelligence models."
        ),
        research_interests='["Hardware Security", "Security for AI", "Bit-Flip Attacks"]',
        display_order=5,
    ),
    Person(
        name="Balaji O S P",
        photo_path="/uploads/people/balaji_osp.jpeg",
        role="Research Scholar",
        designation="Research Scholar",
        department="Dept. of Computer Science and Engineering",
        category="postgraduate",
        bio_html=p(
            "Researcher at IIT Madras working on formal verification and mutation-graded assertion "
            "synthesis for hardware/AI co-design loops (CHIA Hackathon Spotlight Paper, A³ Workshop @ MICRO 2026)."
        ),
        research_interests='["Formal Verification", "AI 4 VLSI", "Hardware Architecture"]',
        email="balajiosp@cse.iitm.ac.in",
        github_url="https://github.com/balajisivanallaperumal",
        display_order=6,
    ),
    # Post Baccalaureate
    Person(
        name="Krishna Kumar",
        photo_path="/uploads/people/krishna_kumar.jpeg",
        role="Post Baccalaureate Fellow",
        designation="Post Baccalaureate Research Fellow",
        department="Dept. of Data Science and AI",
        category="postbacc",
        bio_html=p(
            "Post Baccalaureate Research Fellow at SIMHA Lab working on Physics-Informed Neural Networks "
            "(PINNs), computer vision, and the AGNI flame front detection framework (AIAA SciTech Forum 2027)."
        ),
        research_interests='["PINNs", "Computer Vision", "Combustion", "AI 4 Physics"]',
        display_order=1,
    ),
    # Undergraduate
    Person(
        name="Samrudh Raaj S",
        photo_path="/uploads/people/samrudh_raaj.jpg",
        role="Undergraduate Researcher",
        designation="BTech / BS Student",
        department="Dept. of Data Science and AI",
        category="undergraduate",
        bio_html=p("Undergraduate researcher at SIMHA Lab, Dept. of Data Science and AI, IIT Madras."),
        display_order=1,
    ),
    Person(
        name="Kirthan S",
        photo_path="/uploads/people/kirthan_s.png",
        role="Undergraduate Researcher",
        designation="BTech / BS Student",
        department="Dept. of Data Science and AI",
        category="undergraduate",
        bio_html=p("Undergraduate researcher at SIMHA Lab, Dept. of Data Science and AI, IIT Madras."),
        display_order=2,
    ),
    Person(
        name="Harshvardhan Agrawal",
        photo_path="/uploads/people/harshvardhan_agrawal.jpeg",
        role="Undergraduate Researcher",
        designation="BTech / BS Student",
        department="Dept. of Data Science and AI",
        category="undergraduate",
        bio_html=p("Undergraduate researcher at SIMHA Lab, Dept. of Data Science and AI, IIT Madras."),
        display_order=3,
    ),
    Person(
        name="Vishal V",
        photo_path="/uploads/people/vishal_v.jpg",
        role="Undergraduate Researcher",
        designation="BTech Student",
        department="Dept. of Electrical Engineering",
        category="undergraduate",
        bio_html=p("Undergraduate researcher at SIMHA Lab, Dept. of Electrical Engineering, IIT Madras."),
        display_order=4,
    ),
    # Staff / Project Associates
    Person(
        name="Ananyaa S",
        photo_path="/uploads/people/ananyaa_s.jpg",
        role="Project Associate",
        designation="Project Associate",
        department="Dept. of Data Science and AI",
        category="staff",
        bio_html=p("Project Associate at SIMHA Lab, Wadhwani School of Data Science and AI, IIT Madras."),
        email="ananyaa@iitm.ac.in",
        display_order=1,
    ),
    Person(
        name="Sridevi S M",
        photo_path="/uploads/people/sridevi_sm.png",
        role="Project Staff",
        designation="Project Associate",
        department="Dept. of Data Science and AI",
        category="staff",
        bio_html=p("Project Staff at SIMHA Lab, IIT Madras."),
        display_order=2,
    ),
    # Interns & Visiting Researchers
    Person(
        name="Tahiti Ranjit Roy",
        photo_path="/uploads/people/tahiti_roy.jpg",
        role="Research Intern",
        designation="Research Intern",
        department="SIMHA Lab",
        category="interns",
        bio_html=p("Research Intern at SIMHA Lab, IIT Madras."),
        display_order=1,
    ),
    Person(
        name="N Anand Siva Ram",
        photo_path="/uploads/people/anand_siva_ram.jpeg",
        role="Research Intern",
        designation="Research Intern",
        department="SIMHA Lab",
        category="interns",
        bio_html=p("Research Intern at SIMHA Lab, IIT Madras."),
        display_order=2,
    ),
    Person(
        name="Chirag Sharma",
        photo_path="/uploads/people/chirag_sharma.jpg",
        role="Research Intern",
        designation="Research Intern",
        department="SIMHA Lab",
        category="interns",
        bio_html=p("Research Intern at SIMHA Lab, IIT Madras."),
        display_order=3,
    ),
    Person(
        name="Ansh Bajaj",
        photo_path="/uploads/people/ansh_bajaj.png",
        role="Research Intern",
        designation="Research Intern",
        department="SIMHA Lab",
        category="interns",
        bio_html=p("Research Intern at SIMHA Lab, IIT Madras."),
        display_order=4,
    ),
    Person(
        name="Vignesh K",
        photo_path="/uploads/people/vignesh_k.jpg",
        role="Research Intern",
        designation="Research Intern",
        department="SIMHA Lab",
        category="interns",
        bio_html=p("Research Intern at SIMHA Lab, IIT Madras."),
        display_order=5,
    ),
    Person(
        name="Prabrity",
        photo_path="/uploads/people/placeholder.png",
        role="Research Intern",
        designation="Research Intern",
        department="Dept. of DSAI",
        category="interns",
        bio_html=p("Research Intern at SIMHA Lab, IIT Madras."),
        display_order=6,
    ),
]
db.add_all(people_data)
db.commit()

# Fetch IDs for FK references
dr_patanjali = db.query(Person).filter(Person.name == "Dr. Patanjali SLPSK").first()
sanjaykumar = db.query(Person).filter(Person.name == "Rathod Sanjaykumar Vasant").first()
hari_kheshav = db.query(Person).filter(Person.name == "Hari Kheshav S K").first()
krishna_kumar = db.query(Person).filter(Person.name == "Krishna Kumar").first()
shruthi_b = db.query(Person).filter(Person.name == "B Shruthi").first()
balaji_osp = db.query(Person).filter(Person.name == "Balaji O S P").first()

# --- Research Areas ---
research_areas = [
    ResearchArea(
        title="AI 4 VLSI",
        description_html=pp(
            "We explore how machine learning and agentic methods can accelerate and verify the VLSI and SoC design flow — "
            "from logic synthesis, assertion synthesis, and formal verification to placement and timing closure.",
            "Key problems include AI for SoC verification, mutation-graded formal assertion synthesis for co-design loops, "
            "and graph-based representations for hardware design automation."
        ),
        image_path="/uploads/projects/soc_verification_graph.png",
        display_order=1,
        links_json=jdumps([
            {"title": "CHIA Formal Assertion Synthesis (GitHub)", "url": "https://github.com/balajisivanallaperumal/chia-formal"},
        ]),
        media_json=jdumps([
            {"type": "workshop", "title": "CHIA Hackathon Spotlight Paper at A³ Workshop, MICRO 2026", "url": "https://github.com/balajisivanallaperumal/chia-formal"},
        ]),
        contact_person_id=balaji_osp.id if balaji_osp else (sanjaykumar.id if sanjaykumar else None),
    ),
    ResearchArea(
        title="AI 4 Law",
        description_html=pp(
            "We build AI systems to assist legal practitioners and researchers: "
            "statute retrieval, case law summarization, legal argument mining, and "
            "contract clause classification. Our models are grounded in Indian legal corpora.",
            "We work closely with law schools and legal-tech partners to develop systems "
            "that are interpretable, fair, and aligned with legal standards."
        ),
        image_path="/uploads/research/placeholder.png",
        display_order=2,
        links_json=jdumps([]),
        media_json=jdumps([]),
        contact_person_id=dr_patanjali.id if dr_patanjali else None,
    ),
    ResearchArea(
        title="AI 4 Cybersecurity",
        description_html=pp(
            "Our research targets hardware and model security in AI systems: "
            "bit-flip attacks (Rowhammer and radiation-induced faults) on neural network weights, "
            "adversarial robustness, and scalable hardware/software mitigation strategies.",
            "We analyze fault attack surfaces across diverse DNN architectures and hardware platforms "
            "to design trustworthy and resilient AI deployments."
        ),
        image_path="/uploads/projects/bitflip_ai_fault.jpg",
        display_order=3,
        links_json=jdumps([
            {"title": "DeepHammer (USENIX Security)", "url": "https://www.usenix.org/system/files/sec20-yao.pdf"},
            {"title": "Targeted Bit Trojan (CVPR)", "url": "https://openaccess.thecvf.com/content_CVPR_2020/papers/Rakin_TBT_Targeted_Neural_Network_Attack_With_Bit_Trojan_CVPR_2020_paper.pdf"},
        ]),
        media_json=jdumps([]),
        contact_person_id=hari_kheshav.id if hari_kheshav else None,
    ),
    ResearchArea(
        title="AI 4 Physics",
        description_html=pp(
            "We develop Physics-Informed Neural Networks (PINNs) and scientific machine learning frameworks "
            "to solve PDE-governed physical problems, including high-speed combustion imaging and flame front tracking.",
            "Our AGNI framework combines CNN feature representations with G-equation PDE regularization "
            "to deliver accurate, physics-compliant boundary estimation from noisy high-speed imagery."
        ),
        image_path="/uploads/projects/agni_pinns_arch.png",
        display_order=4,
        links_json=jdumps([
            {"title": "AIAA SciTech Forum 2027", "url": "https://www.aiaa.org/SciTech"},
        ]),
        media_json=jdumps([
            {"type": "paper", "title": "AGNI Paper Accepted at AIAA SciTech Forum 2027", "url": "https://www.aiaa.org/SciTech"},
        ]),
        contact_person_id=krishna_kumar.id if krishna_kumar else (shruthi_b.id if shruthi_b else None),
    ),
]
db.add_all(research_areas)
db.commit()

ra1, ra2, ra3, ra4 = [db.query(ResearchArea).filter(ResearchArea.title == t).first()
                      for t in ["AI 4 VLSI", "AI 4 Law", "AI 4 Cybersecurity", "AI 4 Physics"]]

# --- Publications ---
publications = [
    Publication(
        title="Physics-Informed and Quantitative Extensions to the AGNI Flame Front Detection Framework for High-Speed Imaging",
        authors="Krishna Kumar, Shruthi Balasubramanian",
        venue="AIAA SciTech Forum 2027, Orlando, Florida",
        year=2027,
        month=1,
        pub_type="conference",
        doi_url="https://www.aiaa.org/SciTech",
        research_area_id=ra4.id,
        is_featured=True,
    ),
    Publication(
        title="Mutation-Graded Assertion Synthesis: Formal Collateral for Co-Design Loops",
        authors="Balaji O S P, Patanjali SLPSK, Kamakoti Veezhinathan",
        venue="A³ (Agentic Approaches for Architecture) Workshop at MICRO 2026 (CHIA Hackathon Spotlight Paper), Athens, Greece",
        year=2026,
        month=11,
        pub_type="conference",
        doi_url="https://github.com/balajisivanallaperumal/chia-formal",
        research_area_id=ra1.id,
        is_featured=True,
    ),
]
db.add_all(publications)
db.commit()

# --- Tags ---
tag_names = [
    "VLSI", "SoC Verification", "Hardware Security", "Security for AI",
    "PINNs", "Computer Vision", "Combustion", "Law", "Cybersecurity", "Physics", "ML", "AI"
]
tags = [Tag(name=n, slug=n.lower().replace(" ", "-")) for n in tag_names]
db.add_all(tags)
db.commit()
tag_by_name = {t.name: t for t in db.query(Tag).all()}

# --- Projects (from Google Form Responses) ---
projects_data = [
    Project(
        title="AGNI: Physics-Informed Flame Front Detection Framework",
        summary=(
            "Quantitative combustion analysis depends on accurate flame front tracking, which enables the extraction of "
            "flame properties. AGNI provides a physics-compliant, AI-based framework that eliminates the subjectivity "
            "of conventional algorithmic edge detectors and manual annotation on noisy high-speed flame imagery."
        ),
        problem_statement=(
            "High-speed flame front tracking in a combustion chamber — overcoming low signal-to-noise ratio, intensity "
            "shot noise, window fouling, optical reflections, rapid intensity variations, and internal gradients "
            "unrelated to the true flame boundary."
        ),
        description_html=pp(
            "We use the G-equation as the physics backbone of our project, estimating the flame boundary using the "
            "laminar flame stretch rate and the fuel flow velocity. The G-equation is structured as a residual "
            "calculation function used as our PDE Loss function, regularizing the outputs provided by the "
            "UNet + ResNet34 (encoder) CNN model.",
            "This architecture combines the best of both worlds: learned data representations from the CNN-based model "
            "and physics compliance from the PDE regularizer."
        ),
        fields_text="PINNs, Computer Vision, Combustion",
        people_text="Krishna Kumar, Shruthi Balasubramanian",
        papers_talks="Accepted at AIAA SciTech Forum 2027 (Orlando, Florida); journal manuscript in preparation.",
        links_json=jdumps([
            {"title": "AIAA SciTech Forum 2027", "url": "https://www.aiaa.org/SciTech"},
        ]),
        research_direction=(
            "We have produced promising results and are aiming for a journal submission soon. Next, we will also be "
            "quantizing this PINN model using Shruthi's GrAda-STED method."
        ),
        image_path="/uploads/projects/agni_pinns_arch.png",
        extra_images_json=jdumps([
            "/uploads/projects/agni_flame_demo_1.gif",
            "/uploads/projects/agni_flame_demo_2.gif",
            "/uploads/projects/agni_training_loss_evol.png",
            "/uploads/projects/agni_training_loss_split.png",
            "/uploads/projects/agni_training_metrics_evolution.png",
        ]),
        status="ongoing",
        research_area_id=ra4.id,
        is_active=True,
    ),
    Project(
        title="Bit-Flip Attacks & Mitigations on AI Models",
        summary=(
            "Studying bit-flip attacks on Artificial Intelligence models — flipping bits in stored model weights to "
            "significantly alter predictions — while investigating attack portability across models and hardware "
            "platforms and evaluating scalable software and hardware mitigation strategies."
        ),
        problem_statement=(
            "As AI is deployed in sensitive domains like medical imaging and defense, bit flips — caused naturally by "
            "cosmic radiation or maliciously via Rowhammer electrical interference — can catastrophically degrade "
            "accuracy or induce targeted misclassification with only a tiny number of weight bit changes."
        ),
        description_html=ppp(
            "In this project we systematically measure the impact of diverse bit-flip attack strategies across "
            "multiple AI model families.",
            "We test the impact and portability of bit-flip attacks on previously non-validated AI model architectures "
            "as well as across different hardware platforms.",
            "We evaluate software- and hardware-based mitigation techniques at different scales to characterize "
            "their security guarantees and overhead trade-offs."
        ),
        fields_text="Hardware Security, Security for AI",
        people_text="S K Hari Kheshav",
        papers_talks=None,
        links_json=jdumps([
            {"title": "IEEE Reference Paper (10202628)", "url": "https://ieeexplore.ieee.org/document/10202628/"},
            {"title": "DeepHammer — USENIX Security '20", "url": "https://www.usenix.org/system/files/sec20-yao.pdf"},
            {"title": "Bit-Flip Attack — IEEE ICCV / Xplore (9009040)", "url": "https://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=9009040"},
            {"title": "TBT: Targeted Bit Trojan — CVPR '20", "url": "https://openaccess.thecvf.com/content_CVPR_2020/papers/Rakin_TBT_Targeted_Neural_Network_Attack_With_Bit_Trojan_CVPR_2020_paper.pdf"},
        ]),
        research_direction=(
            "Formulating bit-flip attack spaces across DNN models and testing the plausibility of Bit-Flip Attacks "
            "on previously non-validated AI applications."
        ),
        image_path="/uploads/projects/bitflip_ai_fault.jpg",
        extra_images_json=jdumps([]),
        status="ongoing",
        research_area_id=ra3.id,
        is_active=True,
    ),
    Project(
        title="AI for SoC Verification",
        summary=(
            "Applying artificial intelligence and machine learning methods to automate and accelerate "
            "System-on-Chip (SoC) hardware verification workflows in VLSI design."
        ),
        problem_statement=(
            "Modern SoC verification is one of the largest bottlenecks in chip design turnaround time; "
            "AI-driven verification aims to improve coverage, bug discovery, and efficiency across complex hardware designs."
        ),
        description_html=p(
            "This project explores AI-driven methodologies for System-on-Chip (SoC) verification within the "
            "AI 4 VLSI research track at SIMHA Lab."
        ),
        fields_text="VLSI, SoC Verification",
        people_text="Rathod Sanjaykumar Vasant",
        papers_talks=None,
        links_json=jdumps([]),
        research_direction="Exploring AI-assisted verification techniques for modern SoC architectures.",
        image_path="/uploads/projects/soc_verification_graph.png",
        extra_images_json=jdumps([]),
        status="ongoing",
        research_area_id=ra1.id,
        is_active=True,
    ),
]
db.add_all(projects_data)
db.commit()

# Attach tags to projects
p_agni = db.query(Project).filter(Project.title.like("AGNI%")).first()
p_bitflip = db.query(Project).filter(Project.title.like("Bit-Flip%")).first()
p_soc = db.query(Project).filter(Project.title.like("AI for SoC%")).first()

if p_agni:
    p_agni.tags = [tag_by_name[n] for n in ["PINNs", "Computer Vision", "Combustion", "Physics"] if n in tag_by_name]
if p_bitflip:
    p_bitflip.tags = [tag_by_name[n] for n in ["Hardware Security", "Security for AI", "Cybersecurity"] if n in tag_by_name]
if p_soc:
    p_soc.tags = [tag_by_name[n] for n in ["VLSI", "SoC Verification", "AI"] if n in tag_by_name]
db.commit()

# --- News ---
news_items = [
    News(
        title="Paper Accepted at AIAA SciTech Forum 2027",
        summary=(
            '"Physics-Informed and Quantitative Extensions to the AGNI Flame Front Detection Framework '
            'for High-Speed Imaging" by Krishna Kumar and Shruthi Balasubramanian has been accepted at '
            'AIAA SciTech Forum 2027 in Orlando, Florida (January 2027).'
        ),
        content_html=pp(
            'Our paper titled <strong>"Physics-Informed and Quantitative Extensions to the AGNI Flame Front '
            'Detection Framework for High-Speed Imaging"</strong> by <strong>Krishna Kumar</strong> and '
            '<strong>Shruthi Balasubramanian</strong> has been accepted to the <strong>AIAA SciTech Forum 2027</strong>.',
            'The conference will be held in Orlando, Florida in January 2027.'
        ),
        image_path=None,
        extra_images_json=None,
        source_name="AIAA SciTech Forum 2027 · Orlando, FL",
        source_url="https://www.aiaa.org/SciTech",
        published_date="2026-12-01",
        is_featured=True,
    ),
    News(
        title="CHIA Hackathon Spotlight Paper at A³ Workshop, MICRO 2026",
        summary=(
            '"Mutation-Graded Assertion Synthesis: Formal Collateral for Co-Design Loops" by Balaji O S P, '
            'Dr. Patanjali SLPSK, and Prof. Kamakoti Veezhinathan was presented as a CHIA Hackathon Spotlight '
            'Paper at the A³ (Agentic Approaches for Architecture) Workshop, MICRO 2026 in Athens, Greece.'
        ),
        content_html=pp(
            'Our paper titled <strong>"Mutation-Graded Assertion Synthesis: Formal Collateral for Co-Design Loops"</strong> '
            'by <strong>Balaji O S P</strong>, <strong>Dr. Patanjali SLPSK</strong>, and '
            '<strong>Prof. Kamakoti Veezhinathan</strong> was featured as a <strong>CHIA Hackathon Spotlight Paper</strong> '
            'at the <strong>A³ (Agentic Approaches for Architecture) Workshop</strong> co-located with '
            '<strong>MICRO 2026</strong> in Athens, Greece.',
            'Open-source code, results, and scripts are available on GitHub.'
        ),
        image_path="/uploads/news/micro2026_poster.jpg",
        extra_images_json=jdumps(["/uploads/news/micro2026_talk.jpg"]),
        source_name="A³ Workshop · MICRO 2026 (Athens, Greece)",
        source_url="https://github.com/balajisivanallaperumal/chia-formal",
        published_date="2026-11-01",
        is_featured=True,
    ),
]
db.add_all(news_items)

# --- Conference Deadlines (2027 Upcoming Only) ---
deadlines_data = [
    # ML & AI
    ConferenceDeadline(
        name="ACL 2027",
        category="ml",
        rank="A*",
        deadline_date="2027-01-04",
        deadline_display="Paper / ARR: Jan 4, 2027",
        workshop_info="Co-located workshops (TBD)",
        conference_dates="Aug 17 – 22, 2027",
        location="Kyoto, Japan",
        website_url="https://2027.aclweb.org/",
        is_workshop_only=False,
        display_order=1,
    ),
    ConferenceDeadline(
        name="ICML 2027",
        category="ml",
        rank="A*",
        deadline_date="2027-01-22",
        deadline_display="Abstract: Jan 14, 2027 · Full Paper: Jan 22, 2027",
        workshop_info="Proposals: ~Feb–Mar 2027 · Workshops: Aug 5–6, 2027",
        conference_dates="Jul 31 – Aug 6, 2027",
        location="Rio de Janeiro, Brazil",
        website_url="https://icml.cc/",
        is_workshop_only=False,
        display_order=2,
    ),
    ConferenceDeadline(
        name="ICLR 2027 Workshops",
        category="ml",
        rank="A*",
        deadline_date="2027-02-01",
        deadline_display="Workshop Papers: ~Feb 1, 2027",
        workshop_info="Workshops: Apr 29–30, 2027",
        conference_dates="Apr 26 – 30, 2027",
        location="California, USA",
        website_url="https://iclr.cc/",
        is_workshop_only=True,
        display_order=3,
    ),
    ConferenceDeadline(
        name="CVPR 2027 Workshops",
        category="ml",
        rank="A*",
        deadline_date="2027-03-01",
        deadline_display="Workshop Papers: ~Feb–Mar 2027",
        workshop_info="Co-located CVPR 2027 Workshops",
        conference_dates="Jun 20 – 24, 2027",
        location="Seattle, WA, USA",
        website_url="https://cvpr.thecvf.com/Conferences/2027",
        is_workshop_only=True,
        display_order=4,
    ),
    ConferenceDeadline(
        name="NeurIPS 2027",
        category="ml",
        rank="A*",
        deadline_date="2027-05-15",
        deadline_display="Full Paper: ~Mid-May 2027 (TBD)",
        workshop_info="Workshop Proposals: ~May–Jun 2027 (TBD)",
        conference_dates="Dec 2027",
        location="Europe",
        website_url="https://neurips.cc/",
        is_workshop_only=False,
        display_order=5,
    ),
    # Security
    ConferenceDeadline(
        name="ACM CCS 2027",
        category="security",
        rank="A*",
        deadline_date="2027-01-15",
        deadline_display="Cycle 1: ~Mid-Jan 2027 · Cycle 2: ~Mid-Apr 2027",
        workshop_info="Workshop proposals & papers: Spring–Summer 2027",
        conference_dates="Fall 2027",
        location="TBD",
        website_url="https://www.sigsac.org/ccs.html",
        is_workshop_only=False,
        display_order=6,
    ),
    ConferenceDeadline(
        name="USENIX Security 2027",
        category="security",
        rank="A*",
        deadline_date="2027-01-26",
        deadline_display="Cycle 2 Abstract: Jan 19, 2027 · Full Paper: Jan 26, 2027",
        workshop_info="Co-located workshops (WOOT, CSET, FOCI)",
        conference_dates="Aug 11 – 13, 2027",
        location="Denver, CO, USA",
        website_url="https://www.usenix.org/conference/usenixsecurity27",
        is_workshop_only=False,
        display_order=7,
    ),
    ConferenceDeadline(
        name="IEEE S&P (Oakland) 2027 Workshops",
        category="security",
        rank="A*",
        deadline_date="2027-02-01",
        deadline_display="Workshops (DLS, WOOT, etc.): ~Jan–Feb 2027",
        workshop_info="IEEE S&P 2027 Co-located Workshops",
        conference_dates="May 17 – 19, 2027",
        location="Montreal, Canada",
        website_url="https://www.ieee-security.org/TC/SP-Index.html",
        is_workshop_only=True,
        display_order=8,
    ),
    ConferenceDeadline(
        name="IEEE EuroS&P 2027 Workshops",
        category="security",
        rank="A",
        deadline_date="2027-03-01",
        deadline_display="Co-located Workshops: ~Feb–Mar 2027",
        workshop_info="IEEE EuroS&P 2027 Workshops",
        conference_dates="Jul 5 – 9, 2027",
        location="Madrid, Spain",
        website_url="https://eurosp2027.ieee-security.org/",
        is_workshop_only=True,
        display_order=9,
    ),
    # Hardware & VLSI
    ConferenceDeadline(
        name="CHES 2027 (TCHES)",
        category="hardware",
        rank="A* / HW-Sec",
        deadline_date="2027-01-15",
        deadline_display="Issue 3: Jan 15, 2027 · Issue 4: Apr 15, 2027",
        workshop_info="Co-located hardware security workshops",
        conference_dates="Sep 6 – 9, 2027",
        location="Cancún, Mexico",
        website_url="https://ches.iacr.org/2027/",
        is_workshop_only=False,
        display_order=10,
    ),
    ConferenceDeadline(
        name="ASPLOS 2027 Workshops",
        category="hardware",
        rank="A*",
        deadline_date="2027-02-01",
        deadline_display="Co-located Workshops: ~Jan–Feb 2027",
        workshop_info="ASPLOS 2027 Workshops & Tutorials",
        conference_dates="Apr 11 – 15, 2027",
        location="Heraklion, Crete, Greece",
        website_url="https://www.asplos-conference.org/asplos2027/",
        is_workshop_only=True,
        display_order=11,
    ),
    ConferenceDeadline(
        name="ISCA 2027 Workshops",
        category="hardware",
        rank="A*",
        deadline_date="2027-03-01",
        deadline_display="Co-located Workshops: ~Feb–Mar 2027",
        workshop_info="ISCA 2027 Workshops & Tutorials",
        conference_dates="Jun 5 – 9, 2027",
        location="Atlanta, GA, USA",
        website_url="https://iscaconf.org/",
        is_workshop_only=True,
        display_order=12,
    ),
    ConferenceDeadline(
        name="DAC 2027 Workshops & LBR",
        category="hardware",
        rank="A",
        deadline_date="2027-03-15",
        deadline_display="Workshops / Late-Breaking Results: ~Spring 2027",
        workshop_info="DAC 2027 Workshops & Late-Breaking Results",
        conference_dates="Jul 11 – 14, 2027",
        location="San Jose, CA, USA",
        website_url="https://www.dac.com/",
        is_workshop_only=True,
        display_order=13,
    ),
    ConferenceDeadline(
        name="MICRO 2027",
        category="hardware",
        rank="A*",
        deadline_date="2027-04-15",
        deadline_display="Full Paper: ~Mid-Apr 2027 (TBD)",
        workshop_info="Co-located workshops (e.g., A³ Workshop)",
        conference_dates="Late 2027",
        location="TBD",
        website_url="https://www.microarch.org/",
        is_workshop_only=False,
        display_order=14,
    ),
    ConferenceDeadline(
        name="ICCAD 2027",
        category="hardware",
        rank="A",
        deadline_date="2027-05-01",
        deadline_display="Full Paper: ~Apr–May 2027 (TBD)",
        workshop_info="Workshops & special sessions",
        conference_dates="Fall 2027",
        location="TBD",
        website_url="https://iccad.com/",
        is_workshop_only=False,
        display_order=15,
    ),
    # Industry / Fellowships
    ConferenceDeadline(
        name="Microsoft Research India – Research Fellows (RF) 2027",
        category="industry",
        rank="Fellowship",
        deadline_date="2027-02-15",
        deadline_display="Applications: ~Jan – Mid-Feb 2027",
        workshop_info="Pre-doctoral fellowship (AI, Systems Security, Hardware)",
        conference_dates="2027 Intake",
        location="Bengaluru, India",
        website_url="https://www.microsoft.com/en-us/research/academic-program/research-fellows-program-at-microsoft-research-india/",
        is_workshop_only=False,
        display_order=16,
    ),
    ConferenceDeadline(
        name="Microsoft Research PhD Fellowship 2027",
        category="industry",
        rank="Fellowship",
        deadline_date="2027-02-28",
        deadline_display="Proposals: ~Feb 2027 (Check active call)",
        workshop_info="PhD fellowship (AI, Security, Cryptography, Hardware Systems)",
        conference_dates="2027 Cycle",
        location="Global / India",
        website_url="https://www.microsoft.com/en-us/research/academic-program/microsoft-research-fellowship/",
        is_workshop_only=False,
        display_order=17,
    ),
]
db.add_all(deadlines_data)

# --- Openings ---
openings = [
    Opening(
        position_title="PhD & MS by Research Positions (AI for VLSI, Security & Scientific ML)",
        position_type="phd",
        description_html=p(
            "We are looking for motivated PhD and MS by Research scholars interested in AI for VLSI & SoC verification, "
            "hardware & AI security (bit-flip attacks, adversarial robustness), and physics-informed neural networks."
        ),
        requirements_html=(
            "<ul><li>Strong fundamentals in Machine Learning, Computer Architecture, VLSI, or Security</li>"
            "<li>Valid GATE score or equivalent qualification per IIT Madras research admission norms</li>"
            "<li>Hands-on experience with Python / PyTorch or EDA & hardware verification flows</li></ul>"
        ),
        deadline="2027-04-30",
        apply_url="https://research.iitm.ac.in",
        is_active=True,
    ),
    Opening(
        position_title="Post-Doctoral Research Fellow",
        position_type="postdoc",
        description_html=p(
            "SIMHA Lab welcomes Post-Doctoral Fellowship applications in Secure Intelligent Models, "
            "Hardware Security, AI-driven EDA/Verification, and Trustworthy AI."
        ),
        requirements_html=(
            "<ul><li>PhD in Computer Science, Electrical Engineering, Data Science & AI, or a closely related field</li>"
            "<li>Strong publication record in top venues (ICML, NeurIPS, IEEE S&P, CCS, MICRO, DAC, CHES, etc.)</li></ul>"
        ),
        apply_url="https://research.iitm.ac.in",
        is_active=True,
    ),
    Opening(
        position_title="Post-Baccalaureate Research Fellowship",
        position_type="postbacc",
        description_html=p(
            "Join SIMHA Lab as a full-time Post-Baccalaureate Fellow at WSAI, IIT Madras to work on cutting-edge "
            "research projects and prepare for top-tier publications and graduate programs."
        ),
        requirements_html=(
            "<ul><li>Recent BTech / BE / BS graduate with strong programming and analytical skills</li>"
            "<li>Interest in deep learning, hardware security, VLSI automation, or scientific ML</li></ul>"
        ),
        apply_url="https://research.iitm.ac.in",
        is_active=True,
    ),
    Opening(
        position_title="Research Internships (2027)",
        position_type="internship",
        description_html=p(
            "We offer short-term and semester-long research internships for undergraduate and graduate students "
            "passionate about ML, hardware design, and security."
        ),
        requirements_html=(
            "<ul><li>Strong coding skills in Python/C++ and familiarity with ML frameworks or hardware description languages</li>"
            "<li>Commitment of at least 8–12 weeks for summer internships</li></ul>"
        ),
        deadline="2027-03-15",
        apply_url="https://research.iitm.ac.in",
        is_active=True,
    ),
]
db.add_all(openings)

# --- Gallery ---
cat_team = GalleryCategory(name="Team", slug="team", display_order=1)
cat_conferences = GalleryCategory(name="Conferences & Workshops", slug="conferences", display_order=2)
cat_research = GalleryCategory(name="Research Visuals", slug="research", display_order=3)
db.add_all([cat_team, cat_conferences, cat_research])
db.commit()

gallery_images = [
    GalleryImage(
        image_path="/uploads/gallery/lab_group_photo.jpeg",
        caption="SIMHA Lab Team at IIT Madras",
        alt_text="SIMHA Lab Group Photo",
        event_name="SIMHA Lab Team",
        date_taken="2026-10-19",
        category_id=cat_team.id,
        display_order=1,
    ),
    GalleryImage(
        image_path="/uploads/gallery/micro2026_poster.jpg",
        caption="Balaji O S P presenting the CHIA Hackathon Spotlight Poster at A³ Workshop, MICRO 2026",
        alt_text="MICRO 2026 Poster Presentation",
        event_name="A³ Workshop · MICRO 2026 (Athens, Greece)",
        date_taken="2026-11-01",
        category_id=cat_conferences.id,
        display_order=1,
    ),
    GalleryImage(
        image_path="/uploads/gallery/micro2026_talk.jpg",
        caption="Spotlight Talk: Mutation-Graded Assertion Synthesis at A³ Workshop, MICRO 2026",
        alt_text="MICRO 2026 Spotlight Talk",
        event_name="A³ Workshop · MICRO 2026 (Athens, Greece)",
        date_taken="2026-11-01",
        category_id=cat_conferences.id,
        display_order=2,
    ),
    GalleryImage(
        image_path="/uploads/projects/agni_pinns_arch.png",
        caption="AGNI: Physics-Informed Flame Front Detection Architecture (AIAA SciTech Forum 2027)",
        alt_text="AGNI PINNs Architecture Diagram",
        event_name="AGNI Framework · AI 4 Physics",
        date_taken="2026-11-20",
        category_id=cat_research.id,
        display_order=1,
    ),
    GalleryImage(
        image_path="/uploads/projects/soc_verification_graph.png",
        caption="Signal & Netlist Graph Visualization for AI-Assisted SoC Verification",
        alt_text="SoC Verification Graph",
        event_name="AI for SoC Verification · AI 4 VLSI",
        date_taken="2026-10-25",
        category_id=cat_research.id,
        display_order=2,
    ),
]
db.add_all(gallery_images)

# --- Links (for Resources page) ---
links_data = [
    Link(
        title="IIT Madras Research Admissions Portal",
        url="https://research.iitm.ac.in",
        description="Official portal for MS by Research and PhD admissions at IIT Madras.",
        icon="globe",
        category="resource",
        display_order=1,
    ),
    Link(
        title="Wadhwani School of Data Science and AI (WSAI)",
        url="https://dsai.iitm.ac.in",
        description="Department homepage for WSAI at IIT Madras — academics, faculty, and events.",
        icon="globe",
        category="resource",
        display_order=2,
    ),
    Link(
        title="CHIA Formal Assertion Synthesis (GitHub)",
        url="https://github.com/balajisivanallaperumal/chia-formal",
        description="Open-source code, results, and scripts for our MICRO 2026 A³ Workshop Spotlight Paper.",
        icon="github",
        category="github",
        display_order=3,
    ),
    Link(
        title="AIAA SciTech Forum 2027",
        url="https://www.aiaa.org/SciTech",
        description="Venue for our accepted AGNI Physics-Informed Flame Front Detection paper (Orlando, FL).",
        icon="book",
        category="resource",
        display_order=4,
    ),
]
db.add_all(links_data)

# --- Flowcharts ---
fc1 = Flowchart(title="BTech to PhD Pathway", description="Steps from an undergraduate BTech/BE degree to a PhD at SIMHA Lab, IIT Madras.", display_order=1)
fc2 = Flowchart(title="MS / Direct PhD Pathway", description="Application and interview pathway for M.Tech / MS graduates applying to PhD.", display_order=2)
fc3 = Flowchart(title="Post-Doc & Post-Bacc Pathway", description="Fellowship tracks for PhD and BTech/BE graduates joining SIMHA Lab.", display_order=3)
db.add_all([fc1, fc2, fc3])
db.commit()

fc1_nodes = [
    FlowchartNode(flowchart_id=fc1.id, node_id="1", label="BTech/BE Graduate", position_x=250, position_y=0, node_type="input"),
    FlowchartNode(flowchart_id=fc1.id, node_id="2", label="GATE Qualification", position_x=100, position_y=100),
    FlowchartNode(flowchart_id=fc1.id, node_id="3", label="MS by Research at IITM", position_x=100, position_y=200),
    FlowchartNode(flowchart_id=fc1.id, node_id="4", label="Convert MS to PhD", position_x=100, position_y=300),
    FlowchartNode(flowchart_id=fc1.id, node_id="5", label="Direct PhD (Exceptional)", position_x=400, position_y=100),
    FlowchartNode(flowchart_id=fc1.id, node_id="6", label="PhD at SIMHA Lab", position_x=250, position_y=400, node_type="output"),
]
db.add_all(fc1_nodes)
fc1_edges = [
    FlowchartEdge(flowchart_id=fc1.id, edge_id="e1-2", source_node_id="1", target_node_id="2", label="Via GATE"),
    FlowchartEdge(flowchart_id=fc1.id, edge_id="e1-5", source_node_id="1", target_node_id="5", label="Exceptional record"),
    FlowchartEdge(flowchart_id=fc1.id, edge_id="e2-3", source_node_id="2", target_node_id="3"),
    FlowchartEdge(flowchart_id=fc1.id, edge_id="e3-4", source_node_id="3", target_node_id="4", label="After coursework"),
    FlowchartEdge(flowchart_id=fc1.id, edge_id="e4-6", source_node_id="4", target_node_id="6"),
    FlowchartEdge(flowchart_id=fc1.id, edge_id="e5-6", source_node_id="5", target_node_id="6"),
]
db.add_all(fc1_edges)

fc2_nodes = [
    FlowchartNode(flowchart_id=fc2.id, node_id="1", label="M.Tech / MS Graduate", position_x=250, position_y=0, node_type="input"),
    FlowchartNode(flowchart_id=fc2.id, node_id="2", label="GATE Score / Interview", position_x=250, position_y=100),
    FlowchartNode(flowchart_id=fc2.id, node_id="3", label="Apply on research.iitm.ac.in", position_x=250, position_y=200),
    FlowchartNode(flowchart_id=fc2.id, node_id="4", label="Faculty Interview", position_x=250, position_y=300),
    FlowchartNode(flowchart_id=fc2.id, node_id="5", label="PhD at SIMHA Lab", position_x=250, position_y=400, node_type="output"),
]
db.add_all(fc2_nodes)
fc2_edges = [
    FlowchartEdge(flowchart_id=fc2.id, edge_id="e1-2", source_node_id="1", target_node_id="2"),
    FlowchartEdge(flowchart_id=fc2.id, edge_id="e2-3", source_node_id="2", target_node_id="3"),
    FlowchartEdge(flowchart_id=fc2.id, edge_id="e3-4", source_node_id="3", target_node_id="4", label="Shortlisted"),
    FlowchartEdge(flowchart_id=fc2.id, edge_id="e4-5", source_node_id="4", target_node_id="5", label="Selected"),
]
db.add_all(fc2_edges)

fc3_nodes = [
    FlowchartNode(flowchart_id=fc3.id, node_id="1", label="PhD Graduate", position_x=150, position_y=0, node_type="input"),
    FlowchartNode(flowchart_id=fc3.id, node_id="2", label="BTech/BE Graduate", position_x=400, position_y=0, node_type="input"),
    FlowchartNode(flowchart_id=fc3.id, node_id="3", label="Post-Doc Application", position_x=150, position_y=120),
    FlowchartNode(flowchart_id=fc3.id, node_id="4", label="Post-Bacc Application", position_x=400, position_y=120),
    FlowchartNode(flowchart_id=fc3.id, node_id="5", label="Interview + Proposal", position_x=150, position_y=240),
    FlowchartNode(flowchart_id=fc3.id, node_id="6", label="Interview + SOP", position_x=400, position_y=240),
    FlowchartNode(flowchart_id=fc3.id, node_id="7", label="Post-Doctoral Fellow", position_x=150, position_y=360, node_type="output"),
    FlowchartNode(flowchart_id=fc3.id, node_id="8", label="Post-Bacc Fellow", position_x=400, position_y=360, node_type="output"),
]
db.add_all(fc3_nodes)
fc3_edges = [
    FlowchartEdge(flowchart_id=fc3.id, edge_id="e1-3", source_node_id="1", target_node_id="3"),
    FlowchartEdge(flowchart_id=fc3.id, edge_id="e2-4", source_node_id="2", target_node_id="4"),
    FlowchartEdge(flowchart_id=fc3.id, edge_id="e3-5", source_node_id="3", target_node_id="5"),
    FlowchartEdge(flowchart_id=fc3.id, edge_id="e4-6", source_node_id="4", target_node_id="6"),
    FlowchartEdge(flowchart_id=fc3.id, edge_id="e5-7", source_node_id="5", target_node_id="7", label="Selected"),
    FlowchartEdge(flowchart_id=fc3.id, edge_id="e6-8", source_node_id="6", target_node_id="8", label="Selected"),
]
db.add_all(fc3_edges)

# --- Blog Posts ---
blog_posts = [
    BlogPost(
        title="AGNI: Physics-Informed Flame Front Detection Accepted at AIAA SciTech Forum 2027",
        slug="agni-physics-informed-flame-front-detection-aiaa-2027",
        content_html=(
            "<h2>The Challenge in High-Speed Combustion Imaging</h2>"
            + p(
                "Quantitative combustion analysis relies on accurate flame front tracking, yet raw high-speed imagery "
                "suffers from low signal-to-noise ratio, shot noise, window fouling, and internal intensity gradients "
                "that confuse traditional edge detectors."
            )
            + "<h2>Combining CNNs with the G-Equation</h2>"
            + p(
                "In AGNI, Krishna Kumar and Shruthi Balasubramanian combine a UNet + ResNet34 encoder with a "
                "physics-informed G-equation PDE residual loss. This delivers both strong visual feature extraction "
                "and physics-compliant flame boundaries — accepted at AIAA SciTech Forum 2027 in Orlando, Florida."
            )
        ),
        excerpt=(
            "How our AGNI framework blends UNet+ResNet34 with a G-equation PDE loss for accurate, "
            "physics-compliant flame front detection in high-speed combustion imaging."
        ),
        cover_image_path="/uploads/projects/agni_pinns_arch.png",
        author_id=krishna_kumar.id if krishna_kumar else 1,
        is_published=True,
        published_date="2026-12-01",
    ),
    BlogPost(
        title="CHIA Hackathon Spotlight at MICRO 2026: Mutation-Graded Assertion Synthesis",
        slug="mutation-graded-assertion-synthesis-micro-2026",
        content_html=(
            "<h2>Passing Is Not Catching</h2>"
            + p(
                "LLM-written SystemVerilog assertions often pass on reference RTL while failing to catch real bugs — "
                "either because they are vacuous or merely restate a single RTL line. Hand-writing assertions for "
                "every design point in an agentic co-design loop does not scale."
            )
            + "<h2>Mutation-Graded Refinement</h2>"
            + p(
                "Presented at the A³ (Agentic Approaches for Architecture) Workshop at MICRO 2026 in Athens, Greece "
                "by Balaji O S P, Dr. Patanjali SLPSK, and Prof. Kamakoti Veezhinathan, our mutation-graded loop "
                "raises mean mutant kill rates from 39.1% to 73.9% on tuning samples and 54.5% on held-out mutant banks."
            )
        ),
        excerpt=(
            "Highlights from our CHIA Hackathon Spotlight Paper at the A³ Workshop, MICRO 2026 on "
            "mutation-graded formal assertion synthesis for hardware co-design loops."
        ),
        cover_image_path="/uploads/news/micro2026_poster.jpg",
        author_id=balaji_osp.id if balaji_osp else 1,
        is_published=True,
        published_date="2026-11-01",
    ),
]
db.add_all(blog_posts)

# --- Downloads ---
downloads = [
    Download(
        title="CHIA Formal Assertion Synthesis Code & Scripts",
        description="Open-source implementation, mutant suites, and evaluation scripts from our MICRO 2026 A³ Workshop Spotlight Paper.",
        file_url="https://github.com/balajisivanallaperumal/chia-formal",
        category="code",
        display_order=1,
        is_active=True,
    ),
]
db.add_all(downloads)

# --- Contact Info ---
contact = ContactInfo(
    phone="",
    email="patanjali@dsai.iitm.ac.in",
    address_html="<p>SIMHA Lab<br>Wadhwani School of Data Science and AI (WSAI)<br>New Academic Complex 2 (NAC2)<br>IIT Madras, Chennai - 600036<br>Tamil Nadu, India</p>",
    google_maps_embed_url="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d242.9811914274577!2d80.22704154253009!3d12.991089793043027!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x3a52673043960081%3A0xd18bd9bbda35314e!2sNew%20Acadamic%20Complex%202%20-%20NAC2%20block!5e0!3m2!1sen!2sin!4v1779790991061!5m2!1sen!2sin",
    google_maps_link="https://maps.app.goo.gl/NocLqkPLYRxjKNq76",
    office_hours="Monday - Friday: 9:00 AM - 5:30 PM IST",
)
db.add(contact)

# --- Site Settings ---
site_settings = [
    SiteSetting(key="github_url", value="https://github.com/simha-iitm", value_type="url"),
    SiteSetting(key="linkedin_url", value="https://linkedin.com/company/simha-iitm", value_type="url"),
    SiteSetting(key="twitter_url", value="https://twitter.com/simha_iitm", value_type="url"),
    SiteSetting(key="youtube_url", value="https://youtube.com/@simha-iitm", value_type="url"),
    SiteSetting(key="footer_text",
                value="SIMHA Lab — Secure Intelligent Models and Hardware Architecture | Wadhwani School of Data Science and AI | IIT Madras",
                value_type="text"),
    SiteSetting(key="group_photo_path", value="/uploads/carousel/lab_group_photo.jpeg", value_type="url"),
    SiteSetting(key="show_about", value="1", value_type="text"),
    SiteSetting(key="show_news", value="1", value_type="text"),
    SiteSetting(key="show_deadlines", value="1", value_type="text"),
    SiteSetting(key="show_openings", value="1", value_type="text"),
]
db.add_all(site_settings)

db.commit()
db.close()

print("Database seeded successfully!")
