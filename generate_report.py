"""
Generate SchemaLens_Minor_Project_Report.docx
Based on GP Ahmedabad format template.
All paragraphs use proper alignment - no \n inside justified runs.
"""
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import datetime

doc = Document("Minor_Project_Report_Format_GP_Ahmedabad.docx")
paras = doc.paragraphs

# ── Core helpers ──────────────────────────────────────────────────────────────

def clear_set(p, text, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    """Clear a paragraph and set plain text with Times New Roman 12pt."""
    for run in p.runs:
        run.text = ""
    p.clear()
    p.alignment = align
    p.paragraph_format.space_after  = Pt(6)
    p.paragraph_format.space_before = Pt(0)
    r = p.add_run(text)
    r.bold = bold
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)

def new_body(text, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    """Append a new body paragraph."""
    p = doc.add_paragraph(style="Normal")
    p.alignment = align
    p.paragraph_format.space_after  = Pt(6)
    p.paragraph_format.space_before = Pt(0)
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    return p

def new_numbered_list(items):
    """Append numbered items as individual LEFT-aligned paragraphs."""
    for i, item in enumerate(items, 1):
        p = doc.add_paragraph(style="Normal")
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_after  = Pt(4)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.left_indent  = Pt(0)
        r = p.add_run(f"{i}.  {item}")
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)

def new_bullet_list(items):
    for item in items:
        p = doc.add_paragraph(style="List Paragraph")
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(item)
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)

def img_placeholder(label):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after  = Pt(2)
    run = p.add_run(f"  [ Screenshot: {label} ]  ")
    run.font.size  = Pt(11)
    run.font.name  = "Times New Roman"
    run.font.color.rgb = RGBColor(50, 80, 180)
    run.font.bold  = True
    run.font.italic = True
    rPr = run._r.get_or_add_rPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), "DCE8FF")
    rPr.append(shd)
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_before = Pt(0)
    cap.paragraph_format.space_after  = Pt(10)
    cr = cap.add_run(f"Figure: {label}")
    cr.font.size   = Pt(10)
    cr.font.italic = True
    cr.font.name   = "Times New Roman"
    cr.font.color.rgb = RGBColor(100, 100, 100)

def h1(text):
    p = doc.add_heading(text, level=1)
    for r in p.runs: r.font.name = "Times New Roman"
    return p

def h2(text):
    p = doc.add_heading(text, level=2)
    for r in p.runs: r.font.name = "Times New Roman"
    return p

def h3(text):
    p = doc.add_heading(text, level=3)
    for r in p.runs: r.font.name = "Times New Roman"
    return p

def spacer():
    p = doc.add_paragraph()
    p.paragraph_format.space_after  = Pt(0)
    p.paragraph_format.space_before = Pt(0)

# ══════════════════════════════════════════════════════════════════════════════
# TITLE PAGE
# ══════════════════════════════════════════════════════════════════════════════
for p in paras:
    if "[PROJECT TITLE IN CAPITAL LETTERS]" in p.text:
        clear_set(p, "SCHEMALENS — AI-POWERED DATABASE SCHEMA TOOLKIT", bold=True,
                  align=WD_ALIGN_PARAGRAPH.CENTER)
        break

# Student tables
doc.tables[0].rows[1].cells[1].text = "Jayveer Vora"
doc.tables[0].rows[1].cells[2].text = "22XXXXXXXX"
doc.tables[1].rows[1].cells[1].text = "Jayveer Vora"
doc.tables[1].rows[1].cells[2].text = "22XXXXXXXX"

for p in paras:
    if "[Project Title]" in p.text:
        p.text = p.text.replace("[Project Title]",
                                "SchemaLens — AI-Powered Database Schema Toolkit")
    if "[DD/MM/YYYY]" in p.text:
        p.text = p.text.replace("[DD/MM/YYYY]",
                                datetime.date.today().strftime("%d/%m/%Y"))
    if "[Name of Guide], [Designation]" in p.text:
        p.text = p.text.replace("[Name of Guide], [Designation]",
                                "[Guide Name], Lecturer")
    if "[Student 1 name]" in p.text: p.text = "Jayveer Vora"
    if "[Student 2 name]" in p.text: p.clear()
    if "[Student 3 name]" in p.text: p.clear()

doc.tables[2].rows[1].cells[0].text = "[Guide Name]"
doc.tables[2].rows[2].cells[0].text = "Project Guide"

# ══════════════════════════════════════════════════════════════════════════════
# ABSTRACT
# ══════════════════════════════════════════════════════════════════════════════
for p in paras:
    if "[Abstract text]" in p.text:
        clear_set(p,
            "SchemaLens is a web-based AI-powered tool that converts ER diagram images and "
            "plain English descriptions into proper SQL database schemas. Developers and students "
            "often spend a lot of time writing database schemas manually which is slow and "
            "error-prone. SchemaLens solves this by using the Mistral AI vision model to read "
            "ER diagram images and generate complete SQL scripts automatically. The system also "
            "includes tools to migrate SQL between different database types, generate schemas "
            "from text, manage projects, view conversion history, and an admin panel to manage "
            "users and subscriptions. The frontend is built with Next.js and TypeScript, the "
            "backend uses FastAPI in Python, and the database is PostgreSQL hosted on Neon cloud. "
            "The project covers authentication with OTP-based password reset, subscription plans, "
            "and a full admin control panel.")
        break

for p in paras:
    if "Keywords:" in p.text and "keyword 1" in p.text:
        clear_set(p, "Keywords: AI, SQL, ER Diagram, Schema Generation, FastAPI, Next.js, PostgreSQL")
        break

# ══════════════════════════════════════════════════════════════════════════════
# ACKNOWLEDGMENT
# ══════════════════════════════════════════════════════════════════════════════
for p in paras:
    if "[Acknowledgment text]" in p.text:
        clear_set(p,
            "I would like to express my sincere gratitude to my project guide [Guide Name] for "
            "their constant support and valuable guidance throughout this project. I also thank "
            "the Head of the Computer Engineering Department, Government Polytechnic Ahmedabad, "
            "for providing the necessary resources and facilities. I am grateful to GTU for the "
            "Minor Project subject which gave me the opportunity to build a real-world application. "
            "Finally, I thank my family and friends for their encouragement and support.")
        break

# ══════════════════════════════════════════════════════════════════════════════
# CHAPTER 1
# ══════════════════════════════════════════════════════════════════════════════
replacements_ch1 = {
    "Briefly introduce the area":
        "In software development and database engineering, designing a proper database schema "
        "is one of the first and most important steps. Students and developers usually draw ER "
        "diagrams on paper or whiteboards and then manually write the SQL to create the tables. "
        "This process is repetitive and time-consuming. With recent advances in AI, it is now "
        "possible to automate this step. SchemaLens uses AI to read ER diagrams and generate "
        "correct SQL schemas instantly.",
    "State the problem clearly":
        "Writing SQL schemas manually from ER diagrams is slow, error-prone, and requires "
        "knowledge of SQL syntax for multiple databases like PostgreSQL, MySQL, SQLite, and "
        "others. There is no simple tool that allows students to upload an ER diagram image "
        "and get ready-to-use SQL code. SchemaLens addresses this problem by providing an "
        "AI-based tool that automates the entire process.",
    "What the project covers":
        "Scope: The project covers ER diagram to SQL conversion, text to SQL generation, SQL "
        "migration between databases, project management, history tracking, user authentication, "
        "subscription plans, OTP-based password reset, and an admin panel. "
        "Limitations: The accuracy of AI conversion depends on image quality. Handwritten or "
        "very complex diagrams may not convert perfectly. An active internet connection is "
        "required to use AI features.",
    "One or two lines on what each chapter":
        "Chapter 2 covers the literature survey and existing systems. Chapter 3 describes the "
        "proposed system design. Chapter 4 explains the implementation. Chapter 5 covers "
        "testing and results. The conclusion summarises the work and future scope.",
}

for p in paras:
    for key, val in replacements_ch1.items():
        if key in p.text:
            clear_set(p, val)
            break

objectives = [
    "Convert ER diagram images to SQL automatically using AI.",
    "Support multiple databases: PostgreSQL, MySQL, SQLite, SQL Server, Oracle.",
    "Allow SQL migration between different database dialects.",
    "Generate SQL schemas from plain English text descriptions.",
    "Provide project management with file storage and history tracking.",
    "Implement user authentication, OTP password reset, and subscription plans.",
    "Build an admin panel for user and plan management.",
]
obj_idx = 0
for p in paras:
    if p.style.name == "List Paragraph" and p.text.startswith("Objective"):
        if obj_idx < len(objectives):
            clear_set(p, objectives[obj_idx], align=WD_ALIGN_PARAGRAPH.LEFT)
            obj_idx += 1

# ══════════════════════════════════════════════════════════════════════════════
# CHAPTER 2
# ══════════════════════════════════════════════════════════════════════════════
for p in paras:
    if "Summarise at least 5" in p.text:
        clear_set(p, "The following table summarises existing tools and research related to this project.")
        break

lit_data = [
    ("[1]", "dbdiagram.io — Online tool", "Allows users to design database schemas visually", "No AI, no image input, manual only"),
    ("[2]", "DrawSQL — Schema designer", "Visual schema creation with export", "No text input, no migration tool"),
    ("[3]", "Moon Modeler", "ER diagram design and SQL export", "Desktop only, paid, no AI"),
    ("[4]", "ChatGPT / GPT-4V", "Can read images and generate SQL", "No dedicated tool, no project management"),
    ("[5]", "SQLizer.io", "Convert Excel/CSV to SQL", "No ER diagram support, limited databases"),
]
t3 = doc.tables[3]
for i, (ref, work, done, gap) in enumerate(lit_data):
    if i + 1 < len(t3.rows):
        t3.rows[i+1].cells[0].text = str(i+1)
        t3.rows[i+1].cells[1].text = f"{ref} {work}"
        t3.rows[i+1].cells[2].text = done
        t3.rows[i+1].cells[3].text = gap

for p in paras:
    if "Which problems in the existing system" in p.text:
        clear_set(p,
            "None of the existing tools combine ER diagram image input, AI-based SQL generation, "
            "multi-database support, text-to-SQL, SQL migration, project management, and "
            "subscription management in a single web application. SchemaLens fills all these gaps.")
        break

for p in paras:
    if "Name of organisation or expert" in p.text:
        clear_set(p, "No formal industry visit was conducted for this project.")
        break

# ══════════════════════════════════════════════════════════════════════════════
# CHAPTER 3
# ══════════════════════════════════════════════════════════════════════════════
for p in paras:
    if "Explain your approach" in p.text:
        clear_set(p,
            "SchemaLens was designed as a web application with a clear separation between the "
            "frontend and backend. The frontend handles the user interface and the backend handles "
            "AI processing, database operations, and authentication. Mistral AI was chosen because "
            "it offers both a vision model for reading images and a code model for generating SQL. "
            "PostgreSQL on Neon was chosen for cloud database hosting because it is free for small "
            "projects and provides a stable serverless connection.")
        break

for p in paras:
    if "Insert the general block diagram" in p.text:
        clear_set(p,
            "The system works as follows: The user uploads an ER diagram image or types a text "
            "description. The frontend sends the request to the FastAPI backend. The backend calls "
            "the Mistral AI API. The AI returns the SQL. The backend saves the result to PostgreSQL "
            "and the frontend displays the SQL to the user.")
        break

for p in paras:
    if "Insert circuit diagram, DFD" in p.text:
        clear_set(p,
            "The database has 11 tables: users, images, conversions, projects, project_images, "
            "quick_history, tool_history, payments, user_activity, api_usage, export_logs, and "
            "password_reset_otps. The users table stores account info, hashed passwords, and the "
            "current subscription plan (free / pro / ultimate).")
        break

for p in paras:
    if "Write the algorithm in numbered steps" in p.text:
        clear_set(p, "Algorithm for Quick Convert:", bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
        # Insert steps right after using XML addnext in reverse order
        algo_steps = [
            "User uploads an ER diagram image.",
            "Backend saves the image to the uploads folder.",
            "Image is encoded in base64 and sent to Mistral Pixtral vision model.",
            "AI analyzes the image and identifies tables, columns, and relationships.",
            "AI generates a complete SQL DDL script.",
            "Backend saves the result and returns it to the frontend.",
            "User views the SQL and can copy, export, or save it to a project.",
        ]
        for step in reversed(algo_steps):
            new_p = OxmlElement("w:p")
            pPr  = OxmlElement("w:pPr")
            jc   = OxmlElement("w:jc"); jc.set(qn("w:val"), "left")
            pPr.append(jc)
            new_p.append(pPr)
            r    = OxmlElement("w:r")
            rPr  = OxmlElement("w:rPr")
            rFonts = OxmlElement("w:rFonts")
            rFonts.set(qn("w:ascii"), "Times New Roman")
            rFonts.set(qn("w:hAnsi"), "Times New Roman")
            sz = OxmlElement("w:sz"); sz.set(qn("w:val"), "24")
            rPr.append(rFonts); rPr.append(sz)
            r.append(rPr)
            t_elem = OxmlElement("w:t")
            t_elem.set(qn("xml:space"), "preserve")
            t_elem.text = f"{algo_steps.index(step)+1}.  {step}"
            r.append(t_elem)
            new_p.append(r)
            p._element.addnext(new_p)
        break

# Hardware table
hw_data = [
    ("1", "Operating System",    "Windows 10 / 11",                 "1"),
    ("2", "Frontend Framework",  "Next.js 15, TypeScript",          "1"),
    ("3", "Backend Framework",   "FastAPI (Python 3.11)",           "1"),
    ("4", "Database",            "PostgreSQL 15 — Neon Cloud",      "1"),
    ("5", "AI API",              "Mistral AI — Pixtral, Codestral", "1"),
    ("6", "Payment Gateway",     "Razorpay (Test Mode)",            "1"),
    ("7", "Browser",             "Google Chrome / Firefox",         "1"),
    ("8", "Code Editor",         "Visual Studio Code",              "1"),
]
t4 = doc.tables[4]
while len(t4.rows) - 1 < len(hw_data):
    t4.add_row()
for i, row_data in enumerate(hw_data):
    row = t4.rows[i+1]
    for j, val in enumerate(row_data):
        row.cells[j].text = val

# Cost table
t5 = doc.tables[5]
cost_data = [
    ("1", "Neon PostgreSQL (Free Tier)",    "1", "0", "0"),
    ("2", "Mistral AI API (Free Credits)",  "1", "0", "0"),
    ("3", "Razorpay Test Mode",             "1", "0", "0"),
    ("4", "Hosting (not deployed yet)",     "—", "0", "0"),
]
while len(t5.rows) - 1 < len(cost_data) + 1:
    t5.add_row()
for i, row_data in enumerate(cost_data):
    row = t5.rows[i+1]
    for j, val in enumerate(row_data):
        row.cells[j].text = val
t5.rows[-1].cells[1].text = "Total"
t5.rows[-1].cells[4].text = "Rs. 0"

# Work plan table
t6 = doc.tables[6]
work_data = [
    ("Literature survey and problem definition", "Jayveer Vora", "1"),
    ("Design and planning",                      "Jayveer Vora", "2"),
    ("Frontend implementation",                  "Jayveer Vora", "3"),
    ("Backend implementation",                   "Jayveer Vora", "3"),
    ("Testing, fixes and report writing",         "Jayveer Vora", "2"),
]
for i, (act, member, dur) in enumerate(work_data):
    if i + 1 < len(t6.rows):
        t6.rows[i+1].cells[1].text = act
        t6.rows[i+1].cells[2].text = member
        t6.rows[i+1].cells[3].text = dur

# ══════════════════════════════════════════════════════════════════════════════
# CHAPTER 4: IMPLEMENTATION
# ══════════════════════════════════════════════════════════════════════════════
impl_stages = [
    ("Stage 1 — Database Design",
     "The PostgreSQL schema was designed with 11 tables covering users, projects, conversions, "
     "payments, and activity logs. SQLAlchemy was used as the ORM."),
    ("Stage 2 — Backend Development",
     "FastAPI was used to build REST API endpoints for authentication (register, login, "
     "Google OAuth), project management, AI conversion, payments (Razorpay), and admin operations."),
    ("Stage 3 — AI Integration",
     "Mistral AI Pixtral model is called for image-to-SQL conversion. The image is converted "
     "to base64 and sent with a prompt. Codestral model is used for SQL migration and text-to-SQL."),
    ("Stage 4 — Frontend Development",
     "Next.js with TypeScript and Tailwind CSS was used. Zustand was used for state management "
     "with localStorage persistence."),
    ("Stage 5 — Authentication",
     "bcrypt is used for password hashing. OTP-based password reset was implemented using SMTP "
     "email sending. Google OAuth was added using the google-auth library."),
    ("Stage 6 — Subscription System",
     "Three plans (Free, Pro, Ultimate) were implemented. Razorpay integration handles payment. "
     "The user plan is stored in the database and fetched on every login."),
]

for p in paras:
    if "Describe step by step how the system was built" in p.text:
        clear_set(p, "The project was built in the following stages:")
        # Insert stage paragraphs in reverse order using addnext
        for title, body in reversed(impl_stages):
            # body paragraph
            bp = OxmlElement("w:p")
            bpPr = OxmlElement("w:pPr")
            jc = OxmlElement("w:jc"); jc.set(qn("w:val"), "both")
            sp_after = OxmlElement("w:spacing"); sp_after.set(qn("w:after"), "80")
            bpPr.append(jc); bpPr.append(sp_after)
            bp.append(bpPr)
            br = OxmlElement("w:r")
            brPr = OxmlElement("w:rPr")
            brFonts = OxmlElement("w:rFonts")
            brFonts.set(qn("w:ascii"), "Times New Roman")
            brFonts.set(qn("w:hAnsi"), "Times New Roman")
            bsz = OxmlElement("w:sz"); bsz.set(qn("w:val"), "24")
            brPr.append(brFonts); brPr.append(bsz)
            br.append(brPr)
            bt = OxmlElement("w:t"); bt.set(qn("xml:space"), "preserve")
            bt.text = body
            br.append(bt)
            bp.append(br)
            p._element.addnext(bp)
            # title paragraph (bold)
            tp = OxmlElement("w:p")
            tpPr = OxmlElement("w:pPr")
            tjc = OxmlElement("w:jc"); tjc.set(qn("w:val"), "left")
            sp_b = OxmlElement("w:spacing"); sp_b.set(qn("w:before"), "120"); sp_b.set(qn("w:after"), "40")
            tpPr.append(tjc); tpPr.append(sp_b)
            tp.append(tpPr)
            tr = OxmlElement("w:r")
            trPr = OxmlElement("w:rPr")
            trFonts = OxmlElement("w:rFonts")
            trFonts.set(qn("w:ascii"), "Times New Roman")
            trFonts.set(qn("w:hAnsi"), "Times New Roman")
            tsz = OxmlElement("w:sz"); tsz.set(qn("w:val"), "24")
            tbold = OxmlElement("w:b")
            trPr.append(trFonts); trPr.append(tsz); trPr.append(tbold)
            tr.append(trPr)
            tt = OxmlElement("w:t"); tt.set(qn("xml:space"), "preserve")
            tt.text = title
            tr.append(tt)
            tp.append(tr)
            p._element.addnext(tp)
        break

for p in paras:
    if "Insert photographs of the hardware" in p.text:
        clear_set(p, "Screenshots of the application are provided in Appendix B.")
        break

for p in paras:
    if "Caption of photograph" in p.text:
        p.text = "Figure 2: Screenshots of the SchemaLens Application"
        break

for p in paras:
    if "Include only key code snippets" in p.text:
        clear_set(p,
            "The backend image conversion endpoint receives a base64-encoded image, calls the "
            "Mistral Pixtral model with a structured prompt, receives the generated SQL, saves "
            "it to the database, and returns it to the frontend. Full source code is available "
            "in the project repository.")
        break

# Challenges — each as a separate justified paragraph
challenges = [
    ("GitHub Push Protection blocked pushes with API keys in files.",
     "Replaced all real API keys with placeholders and added sensitive files to .gitignore."),
    ("Ultimate plan was not persisting after logout.",
     "Fixed the auth.ts file which was hardcoding 'free' or 'pro' and ignoring 'ultimate'."),
    ("Mistral API rate limit errors (HTTP 429).",
     "Added retry logic and informative error messages to the user."),
    ("Sidebar scroll was not working.",
     "Changed the sidebar container from overflow-hidden to overflow-y-hidden and added "
     "overflow-y-auto to the nav element inside it."),
]

for p in paras:
    if "Faults found during assembly" in p.text:
        clear_set(p, "The following challenges were faced and resolved during development:")
        for problem, solution in reversed(challenges):
            # Solution paragraph
            sp = OxmlElement("w:p")
            spPr = OxmlElement("w:pPr")
            sjc = OxmlElement("w:jc"); sjc.set(qn("w:val"), "both")
            sp_sp = OxmlElement("w:spacing"); sp_sp.set(qn("w:after"), "80")
            spPr.append(sjc); spPr.append(sp_sp)
            sp.append(spPr)
            # "Solution: " bold
            sr1 = OxmlElement("w:r")
            sr1Pr = OxmlElement("w:rPr")
            sr1F = OxmlElement("w:rFonts"); sr1F.set(qn("w:ascii"),"Times New Roman"); sr1F.set(qn("w:hAnsi"),"Times New Roman")
            sr1sz = OxmlElement("w:sz"); sr1sz.set(qn("w:val"),"24")
            sr1b = OxmlElement("w:b")
            sr1Pr.append(sr1F); sr1Pr.append(sr1sz); sr1Pr.append(sr1b)
            sr1.append(sr1Pr)
            st1 = OxmlElement("w:t"); st1.set(qn("xml:space"),"preserve"); st1.text = "Solution: "
            sr1.append(st1)
            sp.append(sr1)
            # solution text normal
            sr2 = OxmlElement("w:r")
            sr2Pr = OxmlElement("w:rPr")
            sr2F = OxmlElement("w:rFonts"); sr2F.set(qn("w:ascii"),"Times New Roman"); sr2F.set(qn("w:hAnsi"),"Times New Roman")
            sr2sz = OxmlElement("w:sz"); sr2sz.set(qn("w:val"),"24")
            sr2Pr.append(sr2F); sr2Pr.append(sr2sz)
            sr2.append(sr2Pr)
            st2 = OxmlElement("w:t"); st2.set(qn("xml:space"),"preserve"); st2.text = solution
            sr2.append(st2)
            sp.append(sr2)
            p._element.addnext(sp)
            # Problem line
            pp2 = OxmlElement("w:p")
            pp2Pr = OxmlElement("w:pPr")
            pp2jc = OxmlElement("w:jc"); pp2jc.set(qn("w:val"),"left")
            pp2sp = OxmlElement("w:spacing"); pp2sp.set(qn("w:before"),"120"); pp2sp.set(qn("w:after"),"20")
            pp2Pr.append(pp2jc); pp2Pr.append(pp2sp)
            pp2.append(pp2Pr)
            pr2 = OxmlElement("w:r")
            pr2Pr = OxmlElement("w:rPr")
            pr2F = OxmlElement("w:rFonts"); pr2F.set(qn("w:ascii"),"Times New Roman"); pr2F.set(qn("w:hAnsi"),"Times New Roman")
            pr2sz = OxmlElement("w:sz"); pr2sz.set(qn("w:val"),"24")
            pr2b = OxmlElement("w:b")
            pr2Pr.append(pr2F); pr2Pr.append(pr2sz); pr2Pr.append(pr2b)
            pr2.append(pr2Pr)
            pt2 = OxmlElement("w:t"); pt2.set(qn("xml:space"),"preserve"); pt2.text = f"Problem: {problem}"
            pr2.append(pt2)
            pp2.append(pr2)
            p._element.addnext(pp2)
        break

# ══════════════════════════════════════════════════════════════════════════════
# CHAPTER 5: TESTING
# ══════════════════════════════════════════════════════════════════════════════
test_cases = [
    ("Register with valid details",         "Account created, redirected to dashboard",        "Account created successfully",          "Pass"),
    ("Login with wrong password",           "Error: Invalid email or password",                "Error shown correctly",                 "Pass"),
    ("Forgot password OTP flow",            "OTP sent to email, password reset works",         "OTP sent and reset successful",         "Pass"),
    ("Upload ER diagram (PNG)",             "SQL generated with correct tables",               "SQL generated correctly",               "Pass"),
    ("Migrate MySQL to PostgreSQL",         "Converted SQL with PostgreSQL syntax",            "Conversion correct",                    "Pass"),
    ("Generate SQL from text",              "SQL schema matching the description",             "Schema generated correctly",            "Pass"),
    ("Admin changes user plan",             "User plan updated in database",                   "Plan updated, reflects on next login",  "Pass"),
    ("Ultimate plan — unlimited usage",     "No limit warnings, infinity shown in usage",      "Unlimited shown correctly",             "Pass"),
]
t7 = doc.tables[7]
while len(t7.rows) - 1 < len(test_cases):
    t7.add_row()
for i, (tc, exp, act, res) in enumerate(test_cases):
    row = t7.rows[i+1]
    row.cells[0].text = str(i+1)
    row.cells[1].text = tc
    row.cells[2].text = exp
    row.cells[3].text = act
    row.cells[4].text = res

for p in paras:
    if "Present outputs as screenshots" in p.text:
        clear_set(p, "Screenshots of all major features are provided in Appendix B of this report.")
        break

for p in paras:
    if "Caption of result" in p.text:
        p.text = "Figure 3: Results — Key Feature Screenshots"
        break

for p in paras:
    if "Components, circuit or code changed" in p.text:
        clear_set(p,
            "After testing, the following modifications were made: the plan persistence logic in "
            "auth.ts was fixed to correctly handle the Ultimate plan value. The sidebar overflow "
            "CSS was corrected to allow scrolling. The admin panel dropdown was updated to include "
            "the Ultimate option. The Quick Convert page had the conversion prompt section removed "
            "to simplify the interface.")
        break

for p in paras:
    if "Interpret the results" in p.text:
        clear_set(p,
            "All 8 test cases passed successfully. The AI-based SQL generation works accurately "
            "for clear ER diagram images and produces correct SQL for all supported databases. "
            "The subscription system correctly restricts features for free users and unlocks all "
            "features for Ultimate plan users. The admin panel correctly updates user plans in the "
            "database and the changes reflect on the user's next login.")
        break

# ══════════════════════════════════════════════════════════════════════════════
# CONCLUSION
# ══════════════════════════════════════════════════════════════════════════════
for p in paras:
    if "Summarise what was done" in p.text:
        clear_set(p,
            "SchemaLens was successfully built as an AI-powered web tool for database schema "
            "generation. The project covers the full development lifecycle from design to "
            "implementation and testing. All major features including Quick Convert, Migrator, "
            "Generate from Text, History, Profile, Usage, Admin Panel, and OTP Verification were "
            "implemented and tested successfully.")
        break

for p in paras:
    if "Possible improvements" in p.text:
        clear_set(p,
            "1.  Add support for handwritten ER diagram recognition.\n"
            "2.  Allow team collaboration on projects with shared access.\n"
            "3.  Add support for NoSQL databases like MongoDB.\n"
            "4.  Deploy the application on a public server for real users.\n"
            "5.  Add mobile-friendly design for tablet and phone use.",
            align=WD_ALIGN_PARAGRAPH.LEFT)
        break

for p in paras:
    if "Who benefits?" in p.text:
        clear_set(p,
            "This tool is useful for computer engineering students who need to create database "
            "schemas for their projects, and for developers who want to quickly prototype a "
            "database design. It reduces the time needed from hours to seconds. The idea is "
            "commercially viable as a SaaS product with a subscription model (Free, Pro, Ultimate) "
            "which has already been implemented in this project using Razorpay.")
        break

# ══════════════════════════════════════════════════════════════════════════════
# REFERENCES
# ══════════════════════════════════════════════════════════════════════════════
refs = [
    "[1]  Mistral AI, \"Mistral AI API Documentation,\" mistral.ai. https://docs.mistral.ai (accessed Dec. 2026).",
    "[2]  FastAPI, \"FastAPI Documentation,\" fastapi.tiangolo.com. https://fastapi.tiangolo.com (accessed Dec. 2026).",
    "[3]  Next.js, \"Next.js Documentation,\" nextjs.org. https://nextjs.org/docs (accessed Dec. 2026).",
    "[4]  Neon, \"Neon Serverless PostgreSQL,\" neon.tech. https://neon.tech/docs (accessed Dec. 2026).",
    "[5]  Razorpay, \"Razorpay Payment Gateway API,\" razorpay.com. https://razorpay.com/docs (accessed Dec. 2026).",
]
for p in paras:
    if "Use IEEE style" in p.text:
        clear_set(p, "References are listed in IEEE format below.")
ref_paras = [p for p in paras if p.text.startswith("[") and "Surname" in p.text]
for i, rp in enumerate(ref_paras[:5]):
    clear_set(rp, refs[i], align=WD_ALIGN_PARAGRAPH.LEFT)

# ══════════════════════════════════════════════════════════════════════════════
# APPENDIX — Screenshots
# ══════════════════════════════════════════════════════════════════════════════
for p in paras:
    if "Optional. Full source code" in p.text:
        clear_set(p,
            "The following pages contain screenshots of all major features of the SchemaLens "
            "application. Replace each placeholder box with the actual screenshot.")
        break

doc.add_page_break()
h1("APPENDIX B: APPLICATION SCREENSHOTS")
new_body("The screenshots below cover all features built in this project.")

screenshots = [
    ("Quick Convert — Upload ER Diagram Image",             "Chapter 4 — Tools"),
    ("Quick Convert — Generated SQL Output",               "Chapter 4 — Tools"),
    ("Migrator — Input SQL with Source and Target DB",     "Chapter 4 — Tools"),
    ("Migrator — Converted SQL Output",                    "Chapter 4 — Tools"),
    ("Generate — Text Input with Description",             "Chapter 4 — Tools"),
    ("Generate — Generated SQL from Text",                 "Chapter 4 — Tools"),
    ("Dashboard — KPI Cards and Plan Usage",               "Chapter 4 — UI Design"),
    ("Dashboard — Recent Projects and Activity",           "Chapter 4 — UI Design"),
    ("Pricing Page — Free, Pro, and Ultimate Plans",       "Chapter 4 — UI Design"),
    ("Settings Page — Customization Tab",                  "Chapter 4 — UI Design"),
    ("History Page — List of Past Conversions",            "Chapter 4 — History"),
    ("History Page — SQL Preview of a Past Entry",         "Chapter 4 — History"),
    ("Profile Page — Account Details",                     "Chapter 5 — Profile"),
    ("Usage Page — Monthly Stats with Unlimited",          "Chapter 5 — Usage"),
    ("Neon Dashboard — Database Tables Overview",          "Chapter 6 — Database"),
    ("Admin Panel — Control Center with Stats",            "Chapter 7 — Admin"),
    ("Admin Panel — Users List with Plan and Status",      "Chapter 7 — Admin"),
    ("Admin Panel — Change User Plan Dropdown",            "Chapter 7 — Admin"),
    ("Forgot Password — Email Input Page",                 "Chapter 8 — OTP"),
    ("OTP Verification — Enter OTP Page",                  "Chapter 8 — OTP"),
    ("Reset Password — New Password Page",                 "Chapter 8 — OTP"),
]

for label, chapter in screenshots:
    h3(chapter)
    img_placeholder(label)

# ── Save ──────────────────────────────────────────────────────────────────────
doc.save("SchemaLens_Minor_Project_Report.docx")
print("Done! Report saved as SchemaLens_Minor_Project_Report.docx")
