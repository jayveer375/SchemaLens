"""
Generate SchemaLens_Viva_Notes.docx
Short, point-to-point viva preparation notes in easy language.
"""
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

# Page margins
for section in doc.sections:
    section.top_margin    = Cm(2)
    section.bottom_margin = Cm(2)
    section.left_margin   = Cm(2.5)
    section.right_margin  = Cm(2.5)

# ── Helpers ───────────────────────────────────────────────────────────────────
def title(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(20)
    r.font.name = "Calibri"
    r.font.color.rgb = RGBColor(63, 81, 181)

def subtitle(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.font.size = Pt(12)
    r.font.name = "Calibri"
    r.font.color.rgb = RGBColor(100, 100, 100)

def section_heading(text, color=(63, 81, 181)):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after  = Pt(4)
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(13)
    r.font.name = "Calibri"
    r.font.color.rgb = RGBColor(*color)
    # bottom border
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '6')
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), '6366F1')
    pBdr.append(bottom)
    pPr.append(pBdr)

def bullet(text, indent=0):
    p = doc.add_paragraph()
    p.paragraph_format.space_after  = Pt(3)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.left_indent  = Pt(18 + indent * 18)
    r = p.add_run(("    " * indent) + "•  " + text)
    r.font.size = Pt(11)
    r.font.name = "Calibri"

def qa(question, answer):
    """Q&A style — bold Q, normal A."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after  = Pt(2)
    p.paragraph_format.left_indent  = Pt(0)
    r1 = p.add_run("Q: " + question)
    r1.bold = True
    r1.font.size = Pt(11)
    r1.font.name = "Calibri"
    r1.font.color.rgb = RGBColor(30, 60, 150)
    p2 = doc.add_paragraph()
    p2.paragraph_format.space_before = Pt(0)
    p2.paragraph_format.space_after  = Pt(6)
    p2.paragraph_format.left_indent  = Pt(14)
    r2 = p2.add_run("A: " + answer)
    r2.font.size = Pt(11)
    r2.font.name = "Calibri"

def note(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after  = Pt(4)
    r = p.add_run("💡  " + text)
    r.font.size = Pt(10)
    r.font.name = "Calibri"
    r.font.color.rgb = RGBColor(100, 100, 100)
    r.italic = True

def divider():
    p = doc.add_paragraph("─" * 90)
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after  = Pt(2)
    for r in p.runs:
        r.font.size = Pt(7)
        r.font.color.rgb = RGBColor(200, 200, 200)

def gap():
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)

# ══════════════════════════════════════════════════════════════════════════════
# COVER
# ══════════════════════════════════════════════════════════════════════════════
gap(); gap()
title("SchemaLens — Viva Preparation Notes")
subtitle("AI-Powered Database Schema Toolkit")
subtitle("Government Polytechnic Ahmedabad  |  Computer Engineering  |  Sem 5")
gap()
divider()
note("This document is your quick-reference cheat sheet for the external viva. "
     "Read each section before you present. Speak in simple English — don't memorize, just understand.")
divider()
doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# 1. WHAT IS YOUR PROJECT — 30-SECOND INTRO
# ══════════════════════════════════════════════════════════════════════════════
section_heading("1.  What Is Your Project — Say This First")
bullet("SchemaLens is a web-based AI tool.")
bullet("It converts ER diagram images into SQL database schemas automatically.")
bullet("User uploads an image → AI reads it → SQL is generated in seconds.")
bullet("It also converts SQL from one database to another (e.g. MySQL to PostgreSQL).")
bullet("Users can also type a description in English and get SQL from that.")
note("Say: 'SchemaLens saves time for students and developers who need to write database schemas.'")

# ══════════════════════════════════════════════════════════════════════════════
# 2. PROBLEM AND SOLUTION
# ══════════════════════════════════════════════════════════════════════════════
section_heading("2.  Problem and Solution")
bullet("Problem: Writing SQL schemas manually is slow and needs knowledge of SQL syntax.")
bullet("Problem: Different databases (MySQL, PostgreSQL) have different syntax.")
bullet("Problem: No simple tool exists that takes an ER diagram image and gives SQL.")
gap()
bullet("Solution: SchemaLens uses AI to read the image and write the SQL for you.")
bullet("Solution: Migrator converts SQL between databases automatically.")
bullet("Solution: Generate tool creates SQL from plain English text.")

# ══════════════════════════════════════════════════════════════════════════════
# 3. TECH STACK
# ══════════════════════════════════════════════════════════════════════════════
section_heading("3.  Technology Used (Tech Stack)")
bullet("Frontend:   Next.js (React framework) + TypeScript + Tailwind CSS")
bullet("Backend:    FastAPI (Python) — handles all API requests")
bullet("Database:   PostgreSQL — hosted on Neon (free cloud hosting)")
bullet("AI:         Mistral AI — Pixtral model for images, Codestral for SQL")
bullet("Auth:       bcrypt for passwords, Google OAuth for Google login")
bullet("Payments:   Razorpay — for Pro and Ultimate plan subscriptions")
bullet("Email:      SMTP — for sending OTP in forgot password")
note("Faculty may ask: Why FastAPI? Answer: It is fast, easy to write in Python, and auto-generates API docs.")
note("Faculty may ask: Why Neon? Answer: Free cloud PostgreSQL, no local setup needed, accessible from anywhere.")

# ══════════════════════════════════════════════════════════════════════════════
# 4. FEATURES — ONE LINE EACH
# ══════════════════════════════════════════════════════════════════════════════
section_heading("4.  Features — One Line Each")
bullet("Quick Convert:    Upload ER diagram image → get SQL instantly")
bullet("Migrator:         Paste MySQL SQL → get PostgreSQL SQL (or any dialect)")
bullet("Generate:         Type 'hospital database with doctors and patients' → get SQL")
bullet("History:          View all past conversions with search and filter")
bullet("Projects:         Organize files and SQL into named projects")
bullet("Profile:          View and edit account details, change password")
bullet("Usage:            See how many conversions used this month vs your plan limit")
bullet("Pricing:          Free / Pro (₹199) / Ultimate (₹699) plans")
bullet("Admin Panel:      Admin can see all users, change their plan, suspend accounts")
bullet("OTP Verification: Forgot password sends 6-digit OTP to email, valid 10 minutes")

# ══════════════════════════════════════════════════════════════════════════════
# 5. DATABASE TABLES
# ══════════════════════════════════════════════════════════════════════════════
section_heading("5.  Database — What Is Stored")
bullet("users              — name, email, hashed password, plan (free/pro/ultimate)")
bullet("projects           — project name, description, database type, files")
bullet("conversions        — generated SQL, dialect, success/fail, timestamp")
bullet("payments           — Razorpay payment ID, plan purchased, amount, status")
bullet("quick_history      — quick convert results saved per user")
bullet("tool_history       — history for Generate and Migrator tools")
bullet("user_activity      — login, logout, upload activity logs")
bullet("password_reset_otps — OTP code, expiry time, used or not")
note("Total 11 tables. All connected to the users table using user_id foreign key.")

# ══════════════════════════════════════════════════════════════════════════════
# 6. HOW AI WORKS — EXPLAIN THIS CLEARLY
# ══════════════════════════════════════════════════════════════════════════════
section_heading("6.  How the AI Works — Explain This Clearly")
bullet("Step 1: User uploads an ER diagram image (PNG, JPG, WEBP).")
bullet("Step 2: Backend converts the image to base64 format.")
bullet("Step 3: Backend sends image + prompt to Mistral Pixtral AI model via API.")
bullet("Step 4: Pixtral reads the image and identifies tables, columns, relationships.")
bullet("Step 5: AI generates a complete SQL DDL script.")
bullet("Step 6: SQL is returned to the frontend and shown to the user.")
gap()
bullet("For Migrator: SQL text is sent to Codestral model with source and target dialect.")
bullet("For Generate: Text description is sent to Codestral with a SQL generation prompt.")
note("Faculty may ask: What is DDL? Answer: Data Definition Language — CREATE TABLE, ALTER, DROP statements.")
note("Faculty may ask: What is base64? Answer: A way to convert binary files (images) into text so they can be sent in API requests.")

# ══════════════════════════════════════════════════════════════════════════════
# 7. SUBSCRIPTION PLANS
# ══════════════════════════════════════════════════════════════════════════════
section_heading("7.  Subscription Plans")
bullet("Free:     5 conversions/month, 3 projects, 50 AI credits")
bullet("Pro:      50 conversions/month, 25 projects, 150 AI credits — ₹199/month")
bullet("Ultimate: Unlimited everything — ₹699/month")
gap()
bullet("Plan is stored in the users table in the database.")
bullet("When user logs in, plan is fetched from database and loaded in the app.")
bullet("Admin can manually change any user's plan from the admin panel.")
note("Faculty may ask: How does payment work? Answer: Razorpay creates an order, user pays, frontend verifies the payment signature, backend updates the user's plan in the database.")

# ══════════════════════════════════════════════════════════════════════════════
# 8. OTP VERIFICATION
# ══════════════════════════════════════════════════════════════════════════════
section_heading("8.  OTP Verification — Forgot Password")
bullet("User clicks Forgot Password and enters their email.")
bullet("Backend generates a random 6-digit OTP.")
bullet("OTP is saved in the password_reset_otps table with a 10-minute expiry.")
bullet("OTP is sent to the user's email using Python smtplib (SMTP).")
bullet("User enters the OTP on the verification page.")
bullet("If OTP is correct and not expired, user can set a new password.")
bullet("OTP is then marked as used so it cannot be reused.")
note("Faculty may ask: What if OTP expires? Answer: User has to request a new OTP.")
note("Faculty may ask: Why store OTP in database? Answer: So it survives server restarts and can be verified correctly.")

# ══════════════════════════════════════════════════════════════════════════════
# 9. ADMIN PANEL
# ══════════════════════════════════════════════════════════════════════════════
section_heading("9.  Admin Panel")
bullet("Only accessible to users with role = 'admin' in the database.")
bullet("When admin logs in, they go directly to Admin Panel (not dashboard).")
bullet("Admin can see all users, their plans, usage, and account status.")
bullet("Admin can change any user's plan to Free, Pro, or Ultimate.")
bullet("Admin can suspend or delete any user account.")
bullet("Admin can reset monthly conversion count for any user.")
bullet("Admin sees platform stats: total users, active users, plan distribution.")
note("Faculty may ask: How is admin different from normal user? Answer: role column in users table is set to 'admin'. The frontend checks this and redirects to admin panel on login.")

# ══════════════════════════════════════════════════════════════════════════════
# 10. LIKELY VIVA QUESTIONS AND ANSWERS
# ══════════════════════════════════════════════════════════════════════════════
section_heading("10.  Likely Viva Questions and Answers", color=(180, 60, 60))

qa("What is your project about?",
   "SchemaLens is an AI-powered web tool that converts ER diagram images into SQL schemas automatically. It also has tools to migrate SQL between databases and generate SQL from text.")

qa("What is an ER diagram?",
   "ER diagram stands for Entity-Relationship diagram. It shows the tables in a database and the relationships between them. For example, a Student table connected to a Course table.")

qa("What is SQL DDL?",
   "DDL stands for Data Definition Language. It includes SQL commands like CREATE TABLE, ALTER TABLE, and DROP TABLE which are used to define the structure of a database.")

qa("Which AI model did you use?",
   "We used Mistral AI. The Pixtral model is used for reading images and generating SQL. The Codestral model is used for SQL migration and text-to-SQL generation.")

qa("What is FastAPI?",
   "FastAPI is a Python web framework for building REST APIs. It is fast, easy to use, and automatically generates API documentation.")

qa("What is REST API?",
   "REST API is a way for the frontend and backend to communicate. The frontend sends HTTP requests (GET, POST, PUT, DELETE) and the backend sends back responses in JSON format.")

qa("What database did you use and where is it hosted?",
   "We used PostgreSQL hosted on Neon, which is a free cloud-based PostgreSQL service. It is accessible from anywhere without needing a local database setup.")

qa("What is bcrypt?",
   "bcrypt is a password hashing algorithm. It converts a plain text password into a secure hash before storing it in the database, so the actual password is never saved.")

qa("What is OTP?",
   "OTP stands for One Time Password. It is a 6-digit code sent to the user's email for password reset. It is valid for only 10 minutes and can be used only once.")

qa("What are the three subscription plans?",
   "Free plan has 5 conversions per month. Pro plan at Rs.199 per month has 50 conversions. Ultimate plan at Rs.699 per month has unlimited conversions and all features unlocked.")

qa("How does payment work?",
   "Razorpay creates a payment order. The user completes the payment in the Razorpay popup. The frontend sends the payment details to the backend which verifies the signature and updates the user's plan in the database.")

qa("What is Zustand?",
   "Zustand is a state management library for React. It stores the user's login session, subscription data, and projects in memory and also saves them to localStorage so they persist on page reload.")

qa("What is the difference between frontend and backend?",
   "Frontend is what the user sees and interacts with — built in Next.js. Backend handles logic, database, and AI — built in FastAPI Python. They communicate through REST API.")

qa("What challenges did you face?",
   "Main challenges were: GitHub blocking pushes with API keys in files, the Ultimate plan not persisting after logout due to a bug in the frontend code, and Mistral API rate limit errors during heavy testing.")

qa("What is the scope for future improvements?",
   "We can add support for handwritten ER diagrams, team collaboration on projects, NoSQL database support, and deploy the application on a public server.")

# ══════════════════════════════════════════════════════════════════════════════
# 11. KEY NUMBERS TO REMEMBER
# ══════════════════════════════════════════════════════════════════════════════
section_heading("11.  Key Numbers to Remember")
bullet("11 database tables in total")
bullet("3 subscription plans: Free, Pro (₹199), Ultimate (₹699)")
bullet("3 main tools: Quick Convert, Migrator, Generate")
bullet("6-digit OTP, valid for 10 minutes")
bullet("2 AI models: Pixtral (images), Codestral (SQL text)")
bullet("5 supported databases: PostgreSQL, MySQL, SQLite, SQL Server, Oracle")
bullet("8 test cases — all passed")

# ══════════════════════════════════════════════════════════════════════════════
# 12. HOW TO DEMONSTRATE — STEP BY STEP
# ══════════════════════════════════════════════════════════════════════════════
section_heading("12.  How to Demonstrate — Follow This Order")
bullet("Step 1: Open the app and show the login page.")
bullet("Step 2: Login with your account and show the dashboard.")
bullet("Step 3: Go to Quick Convert, upload an ER diagram, show the generated SQL.")
bullet("Step 4: Go to Migrator, paste MySQL SQL, convert to PostgreSQL, show result.")
bullet("Step 5: Go to Generate, type a description, show the generated SQL.")
bullet("Step 6: Go to History, show past conversions.")
bullet("Step 7: Go to Pricing, show the three plans.")
bullet("Step 8: Go to Settings and show the admin panel (login as admin first).")
bullet("Step 9: Show the Neon database dashboard with the tables.")
note("Keep the backend running (uvicorn app:app --reload) and frontend running (npm run dev) before the viva.")
note("Have an ER diagram image ready to upload for the demo.")

divider()
gap()
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("All the best for your Viva!  🎯")
r.bold = True
r.font.size = Pt(14)
r.font.name = "Calibri"
r.font.color.rgb = RGBColor(63, 81, 181)

doc.save("SchemaLens_Viva_Notes.docx")
print("Done! Viva notes saved as SchemaLens_Viva_Notes.docx")
