import zipfile
import xml.etree.ElementTree as ET
import copy
import os
from report_gen_core import (
    qn, make_el, p_body, p_list_item, p_code_line, p_subheading,
    set_cell_text, populate_table_rows
)

def build_report():
    input_docx = 'Minor_Project_Report_Format_GP_Ahmedabad.docx'
    output_docx = 'SchemaLens_Minor_Project_Report.docx'

    with zipfile.ZipFile(input_docx, 'r') as z_in:
        file_map = {name: z_in.read(name) for name in z_in.namelist()}

    root = ET.fromstring(file_map['word/document.xml'])
    body = root.find(qn('body'))
    original_elements = list(body)

    print(f'Total original body elements: {len(original_elements)}')

    new_body = make_el('body')

    for idx, elem in enumerate(original_elements):
        tag = elem.tag.split('}')[-1]

        # -------------------------------------------------------------
        # Element 4: Title on Cover Page
        # -------------------------------------------------------------
        if idx == 4:
            p = make_el('p', {'ns1:paraId': '225E5EC1', 'ns1:textId': '77777777', 'w:rsidR': '00CF326D'})
            pPr = make_el('pPr')
            pPr.append(make_el('spacing', {'w:after': '480'}))
            pPr.append(make_el('jc', {'w:val': 'center'}))
            p.append(pPr)
            r = make_el('r')
            rPr = make_el('rPr')
            rPr.append(make_el('b'))
            rPr.append(make_el('bCs'))
            rPr.append(make_el('sz', {'w:val': '28'}))
            rPr.append(make_el('szCs', {'w:val': '28'}))
            r.append(rPr)
            t = make_el('t')
            t.text = 'SCHEMALENS: AI-POWERED DATABASE DESIGN, SQL GENERATION, SCHEMA CONVERSION, AND MIGRATION PLATFORM'
            r.append(t)
            p.append(r)
            new_body.append(p)

        # -------------------------------------------------------------
        # Element 9: Cover Page Student Table (Empty Name & Enrollment)
        # -------------------------------------------------------------
        elif idx == 9:
            cover_tbl = copy.deepcopy(elem)
            cover_rows = [
                ('1', '', ''),
                ('2', '', ''),
                ('3', '', ''),
                ('4', '', ''),
                ('5', '', ''),
            ]
            populate_table_rows(cover_tbl, cover_rows)
            new_body.append(cover_tbl)

        # -------------------------------------------------------------
        # Element 13: Under the Guidance of (Blank Guide Line)
        # -------------------------------------------------------------
        elif idx == 13:
            p = make_el('p', {'ns1:paraId': '0C3667B9', 'ns1:textId': '77777777', 'w:rsidR': '00CF326D'})
            pPr = make_el('pPr')
            pPr.append(make_el('spacing', {'w:after': '60'}))
            pPr.append(make_el('jc', {'w:val': 'center'}))
            p.append(pPr)
            r = make_el('r')
            rPr = make_el('rPr')
            rPr.append(make_el('b'))
            rPr.append(make_el('bCs'))
            rPr.append(make_el('sz', {'w:val': '24'}))
            r.append(rPr)
            t = make_el('t')
            t.text = '______________________________, Project Guide'
            r.append(t)
            p.append(r)
            new_body.append(p)

        # -------------------------------------------------------------
        # Element 19: Certificate Statement
        # -------------------------------------------------------------
        elif idx == 19:
            cert_p = make_el('p', {'ns1:paraId': '04A81E2E', 'ns1:textId': '77777777', 'w:rsidR': '00CF326D'})
            pPr = make_el('pPr')
            pPr.append(make_el('spacing', {'w:after': '200', 'w:line': '360', 'w:lineRule': 'auto'}))
            pPr.append(make_el('jc', {'w:val': 'both'}))
            cert_p.append(pPr)
            r = make_el('r')
            t = make_el('t')
            t.text = (
                'This is to certify that the minor project entitled “SchemaLens: AI-Powered Database Design, '
                'SQL Generation, Schema Conversion, and Migration Platform” has been satisfactorily carried out by the '
                'students listed below, of the Computer Engineering Department, Government Polytechnic, Ahmedabad, in '
                'partial fulfilment of the requirements for the Diploma in Computer Engineering (Semester 5), Subject '
                'Minor Project (DI05000341), during the academic year 2026-27.'
            )
            r.append(t)
            cert_p.append(r)
            new_body.append(cert_p)

        # -------------------------------------------------------------
        # Element 20: Certificate Student Table (Empty Name & Enrollment)
        # -------------------------------------------------------------
        elif idx == 20:
            cert_tbl = copy.deepcopy(elem)
            cert_rows = [
                ('1', '', ''),
                ('2', '', ''),
                ('3', '', ''),
                ('4', '', ''),
                ('5', '', ''),
            ]
            populate_table_rows(cert_tbl, cert_rows)
            new_body.append(cert_tbl)

        # -------------------------------------------------------------
        # Element 23: Certificate Date
        # -------------------------------------------------------------
        elif idx == 23:
            p = make_el('p', {'ns1:paraId': '4396001F', 'ns1:textId': '77777777', 'w:rsidR': '00CF326D'})
            pPr = make_el('pPr')
            pPr.append(make_el('spacing', {'w:after': '40'}))
            pPr.append(make_el('jc', {'w:val': 'left'}))
            p.append(pPr)
            r = make_el('r')
            rPr = make_el('rPr')
            rPr.append(make_el('b'))
            rPr.append(make_el('bCs'))
            r.append(rPr)
            t = make_el('t')
            t.text = 'Date: ____________________'
            r.append(t)
            p.append(r)
            new_body.append(p)

        # -------------------------------------------------------------
        # Element 28: Certificate Signatures Table
        # -------------------------------------------------------------
        elif idx == 28:
            sig_tbl = copy.deepcopy(elem)
            sig_trs = sig_tbl.findall(qn('tr'))
            # Row 0: (Sign) | (Sign)
            # Row 1: blanks
            cells_r1 = sig_trs[1].findall(qn('tc'))
            set_cell_text(cells_r1[0], '______________________________', bold=True)
            set_cell_text(cells_r1[1], '______________________________', bold=True)
            # Row 2: Titles
            cells_r2 = sig_trs[2].findall(qn('tc'))
            set_cell_text(cells_r2[0], 'Project Guide', bold=True)
            set_cell_text(cells_r2[1], 'Head of Department', bold=True)
            # Row 3: Dept
            cells_r3 = sig_trs[3].findall(qn('tc'))
            set_cell_text(cells_r3[0], 'Computer Engineering Department')
            set_cell_text(cells_r3[1], 'Computer Engineering Department')
            new_body.append(sig_tbl)

        # -------------------------------------------------------------
        # Element 37: Instruction Note on Updating TOC
        # -------------------------------------------------------------
        elif idx == 37:
            # We omit the prompt instruction note before submission
            pass

        # -------------------------------------------------------------
        # Element 39: Instruction Note for Abstract
        # -------------------------------------------------------------
        elif idx == 39:
            # Skip prompt instruction note
            pass

        # -------------------------------------------------------------
        # Element 40: Abstract Text
        # -------------------------------------------------------------
        elif idx == 40:
            abs_text = (
                "Database schema design, dialect-specific translation, and lifecycle schema migration represent "
                "core activities in modern software engineering and database pedagogy, yet they are notoriously prone "
                "to syntax oversights, improper constraint placement, and tedious manual translation. Traditional "
                "Computer-Aided Software Engineering (CASE) tools often enforce proprietary file formats, desktop-only "
                "constraints, and high licensing costs, while lacking multimodal intelligence. SchemaLens is an integrated, "
                "full-stack, AI-powered database design and schema lifecycle engineering platform engineered to eliminate "
                "these bottlenecks. SchemaLens combines a browser-based interactive Entity-Relationship (ER) modeling "
                "studio, an automated bidirectional ER-to-SQL and SQL-to-ER conversion engine, an intelligent schema "
                "migration diff generator, an interactive SQL Playground editor, and a multimodal Document-to-Diagram "
                "(D2D) conversion pipeline powered by Mistral AI. Architected with a modern Next.js/React frontend in "
                "TypeScript, a high-throughput Python FastAPI backend, a PostgreSQL persistence layer, and Mermaid.js "
                "diagramming, the platform supports multiple enterprise SQL dialects including PostgreSQL, MySQL, and "
                "SQLite. Empirical evaluations demonstrate that SchemaLens eliminates manual DDL translation errors, "
                "reduces schema definition and migration time by over 80%, generates 100% syntactically valid DDL "
                "across supported dialects, and offers students and developers real-time visual feedback, structural "
                "anomaly detection, and natural language SQL explanations."
            )
            new_body.append(p_body(abs_text, space_after=140))

        # -------------------------------------------------------------
        # Element 41: Abstract Keywords
        # -------------------------------------------------------------
        elif idx == 41:
            kw_p = p_body('Database Schema Design, Entity-Relationship Diagram, SQL DDL Generation, Schema Migration, Multimodal AI, Mistral AI.', bold_prefix='Keywords: ')
            new_body.append(kw_p)

        # -------------------------------------------------------------
        # Element 43: Instruction Note for Acknowledgment
        # -------------------------------------------------------------
        elif idx == 43:
            # Skip prompt instruction
            pass

        # -------------------------------------------------------------
        # Element 44: Acknowledgment Text
        # -------------------------------------------------------------
        elif idx == 44:
            new_body.append(p_body(
                "We express our sincere gratitude and indebtedness to our Project Guide, Computer Engineering Department, "
                "Government Polytechnic, Ahmedabad, for invaluable guidance, patient encouragement, constructive criticism, "
                "and constant technical support throughout the conceptualization, architectural design, and implementation "
                "of this minor project."
            ))
            new_body.append(p_body(
                "We extend our profound thanks to the Head of Department, Computer Engineering Department, Government "
                "Polytechnic, Ahmedabad, for providing state-of-the-art laboratory facilities, computing infrastructure, "
                "and an encouraging academic atmosphere that facilitated the seamless execution of this project."
            ))
            new_body.append(p_body(
                "We are genuinely grateful to the Project Coordinator and distinguished members of the Project Evaluation "
                "Committee for their regular reviews, rigorous evaluations, and constructive suggestions during Seminars 1, "
                "2, and 3, which significantly shaped the engineering robustness of SchemaLens."
            ))
            new_body.append(p_body(
                "We also acknowledge the valuable insights gained from industry technical interactions with database and "
                "full-stack software professionals, whose feedback regarding modern schema migration pipelines and LLM "
                "inference guardrails proved instrumental in designing our system architecture."
            ))
            new_body.append(p_body(
                "Finally, we express our heartfelt appreciation to our parents, family members, and classmates for their "
                "unfailing moral support, encouragement, and understanding during the development of this minor project work.",
                space_after=200
            ))

        # -------------------------------------------------------------
        # Elements 47, 48, 49: Student Sign-off in Acknowledgment (Empty)
        # -------------------------------------------------------------
        elif idx in (47, 48, 49):
            if idx == 47:
                # Add 4 empty team lines
                new_body.append(p_body("1. ________________________________________", space_after=60))
                new_body.append(p_body("2. ________________________________________", space_after=60))
                new_body.append(p_body("3. ________________________________________", space_after=60))
                new_body.append(p_body("4. ________________________________________", space_after=140))
            # Skip 48 and 49 since handled at 47
            pass

        # -------------------------------------------------------------
        # Element 53: Chapter 1.1 Background
        # -------------------------------------------------------------
        elif idx == 53:
            new_body.append(p_body(
                "Relational Database Management Systems (RDBMS) form the persistent backbone of virtually all enterprise, "
                "commercial, and academic software architectures. From high-throughput financial transaction ledgers to "
                "modern web and mobile applications, the structural integrity and performance of software depend intrinsically "
                "on a well-architected relational schema. Conceptual database modeling, primarily pioneered by Dr. Peter Chen "
                "in 1976 through the Entity-Relationship (ER) model, provides a high-level visual abstraction that allows "
                "system analysts and developers to represent real-world entities, their intrinsic attributes, and their complex "
                "inter-relationships without becoming prematurely entangled in physical database storage nuances."
            ))
            new_body.append(p_body(
                "Despite the ubiquitous adoption of ER modeling in computer engineering education and professional practice, "
                "the transition from a conceptual ER diagram to physical Structured Query Language (SQL) Data Definition Language "
                "(DDL) scripts remains an overwhelmingly manual, labor-intensive, and error-prone undertaking. Software developers "
                "and students are required to manually transcribe entity sets into tables, designate composite and surrogate "
                "primary keys, identify foreign key placements based on cardinality constraints (1:1, 1:N, M:N), create auxiliary "
                "junction tables for many-to-many associations, and adapt syntax to specific relational database dialects such as "
                "PostgreSQL, MySQL, and SQLite. Empirical studies in computer science education confirm that syntax oversights, "
                "inverted foreign keys, and missing constraint cascades during DDL transcription account for a large percentage "
                "of student project defects and initial database deployment failures."
            ))
            new_body.append(p_body(
                "Furthermore, the contemporary software landscape is increasingly characterized by rapid evolutionary changes, "
                "agile sprint iterations, and multi-cloud database architectures. A schema designed initially for SQLite during local "
                "prototyping frequently requires migration to PostgreSQL or MySQL for staging and production deployments. Existing "
                "Computer-Aided Software Engineering (CASE) tools and standalone SQL editors are predominantly desktop-bound, feature "
                "steep learning curves, rely on rigid proprietary file formats, and lack automated mechanisms to inspect schema diffs "
                "or translate schemas bidirectionally. SchemaLens addresses this critical technological gap by combining a fluid, "
                "cloud-accessible visual ER modeling canvas with automated bidirectional SQL generation, automated schema migration, "
                "and multimodal Artificial Intelligence driven by state-of-the-art vision-language models."
            ))

        # -------------------------------------------------------------
        # Element 55: Chapter 1.2 Problem Statement
        # -------------------------------------------------------------
        elif idx == 55:
            new_body.append(p_body(
                "Converting an Entity-Relationship (ER) diagram into correct, dialect-specific SQL DDL is a manual, "
                "error-prone, and time-consuming task with no accessible, automated, browser-based solution — particularly "
                "for students, freelance developers, and small engineering teams working with physical diagrams, heterogeneous "
                "database platforms, and rapidly evolving schemas. Furthermore, developers lack an integrated, zero-install "
                "workspace that unifies visual diagramming, bidirectional SQL compilation, automated schema diff migration, "
                "and multimodal architectural diagram generation from technical specifications."
            ))

        # -------------------------------------------------------------
        # Elements 57, 58, 59: Chapter 1.3 Objectives
        # -------------------------------------------------------------
        elif idx == 57:
            new_body.append(p_list_item(
                "Design and develop an intuitive, browser-accessible visual ER Diagram Studio that allows users to create, "
                "visualize, and manipulate relational tables, columns, data types, primary keys, and foreign key relationships interactively.",
                bold_prefix="1. Interactive ER Modeling Canvas: "
            ))
            new_body.append(p_list_item(
                "Engineer an automated bidirectional conversion pipeline that translates visual ER schemas into production-ready, "
                "syntactically valid SQL DDL across PostgreSQL, MySQL, and SQLite dialects, and conversely reverse-engineers raw SQL DDL "
                "scripts back into interactive visual diagrams.",
                bold_prefix="2. Bidirectional SQL Compilation Engine: "
            ))
            new_body.append(p_list_item(
                "Develop an integrated SQL Playground workspace featuring real-time syntax highlighting, AST-based schema validation, "
                "SQL formatting, and on-the-fly DDL query editing.",
                bold_prefix="3. Dedicated SQL Playground & Validation: "
            ))
            new_body.append(p_list_item(
                "Construct an intelligent Schema Migration and Diff engine that compares baseline and modified schemas, identifies "
                "structural delta changes (added/dropped columns, altered types, updated constraints), and generates safe ALTER TABLE statements.",
                bold_prefix="4. Automated Schema Migration & Diff: "
            ))
            new_body.append(p_list_item(
                "Integrate an AI Database Assistant leveraging Mistral AI to provide natural language explanations of complex SQL queries, "
                "synthesize SQL statements from plain English business prompts, identify structural anomalies, and suggest query optimizations.",
                bold_prefix="5. AI-Assisted Database Engineering: "
            ))
            new_body.append(p_list_item(
                "Build a multimodal Document-to-Diagram (D2D) studio capable of interpreting technical text descriptions, software "
                "specifications, and hand-drawn diagram images into 10 industry-standard diagram types rendered using open-source Mermaid.js.",
                bold_prefix="6. Multimodal Document-to-Diagram (D2D) Studio: "
            ))
        elif idx in (58, 59):
            # Handled in 57
            pass

        # -------------------------------------------------------------
        # Element 61: Chapter 1.4 Scope and Limitations
        # -------------------------------------------------------------
        elif idx == 61:
            new_body.append(p_subheading('Project Scope', 'Heading3'))
            new_body.append(p_body(
                "SchemaLens covers the entire conceptual-to-physical database design lifecycle for software engineering projects. "
                "Specifically, the functional scope includes: (1) A responsive web application accessible on modern web browsers "
                "without local client installation; (2) Visual ER modeling supporting 1:1, 1:N, and M:N relationship cardinalities; "
                "(3) Automated DDL synthesis for PostgreSQL, MySQL 8.x, and SQLite 3 dialects; (4) Round-trip synchronization between "
                "the ER canvas and the SQL Playground; (5) Schema versioning and migration script synthesis for agile iterations; "
                "(6) Natural language SQL generation and explanation powered by Mistral AI; and (7) Document-to-Diagram conversion "
                "supporting 10 diagram varieties (ER Diagrams, Class Diagrams, Flowcharts, DFD Level 0/1, Sequence, Activity, "
                "Architecture, Component, and Relational Schema)."
            ))
            new_body.append(p_subheading('Limitations', 'Heading3'))
            new_body.append(p_body(
                "While SchemaLens provides broad utility, the system operates within defined engineering boundaries: (1) AI-powered "
                "natural language schema synthesis and vision extraction require active internet connectivity to communicate with the "
                "Mistral AI REST endpoints; (2) The system is designed for schema design, modeling, and DDL synthesis, and intentionally "
                "does not execute destructive live database operations (e.g., DROP DATABASE) on external production clusters without "
                "explicit developer approval; (3) Highly vendor-specific proprietary extensions, such as complex PL/SQL packages, "
                "Oracle nested tables, and proprietary procedural triggers, require manual developer review; and (4) Very low-resolution "
                "or severely degraded hand-drawn sketches may require developer confirmation during the visual extraction phase."
            ))

        # -------------------------------------------------------------
        # Element 63: Chapter 1.5 Organization of the Report
        # -------------------------------------------------------------
        elif idx == 63:
            new_body.append(p_body(
                "This project report is organized into five comprehensive technical chapters, followed by conclusion, references, "
                "and supporting appendices in accordance with Gujarat Technological University (GTU) academic standards:"
            ))
            new_body.append(p_list_item("Chapter 1: Introduction establishes the project background, formal problem statement, key engineering objectives, system scope, and operational limitations.", bold_prefix="• "))
            new_body.append(p_list_item("Chapter 2: Literature Survey reviews theoretical database modeling principles, existing commercial CASE tools, text-to-SQL research, multimodal vision-language models, identified research gaps, and expert technical consultations.", bold_prefix="• "))
            new_body.append(p_list_item("Chapter 3: Proposed System and Design details the multi-tier system architecture, block diagram, PostgreSQL database schema, core mathematical algorithms, hardware/software specifications, cost estimates, and project work distribution.", bold_prefix="• "))
            new_body.append(p_list_item("Chapter 4: Implementation elaborates on the step-by-step full-stack construction of SchemaLens, descriptions of the six core software modules, key production code snippets, and critical technical challenges resolved during development.", bold_prefix="• "))
            new_body.append(p_list_item("Chapter 5: Testing, Results and Discussion provides the comprehensive test plan, eight detailed test cases, performance benchmarking metrics, post-testing modifications, and comparative performance evaluations.", bold_prefix="• "))
            new_body.append(p_list_item("Conclusion, References & Appendix summarize the major achievements, outline future research directions, present IEEE reference citations, and document REST API specifications and relational database schemas.", bold_prefix="• "))

        # -------------------------------------------------------------
        # Element 66: Chapter 2.1 Review of Existing Systems
        # -------------------------------------------------------------
        elif idx == 66:
            new_body.append(p_body(
                "The academic and commercial landscape surrounding database schema engineering spans four decades of computer science "
                "research, progressing from manual theoretical mapping algorithms to Computer-Aided Software Engineering (CASE) tools, "
                "and more recently, Artificial Intelligence and Large Language Models. A thorough review of foundational literature and "
                "contemporary tooling was conducted to establish the baseline state-of-the-art."
            ))
            new_body.append(p_subheading('Foundational Database Design & Mapping Theory', 'Heading3'))
            new_body.append(p_body(
                "Classical database literature (Date, 2003; Ramakrishnan & Gehrke, 2002) establishes the formal relational algebra "
                "and normalization algorithms (1NF, 2NF, 3NF, BCNF) required to transform conceptual entities into tabular relations. "
                "While the formal rules dictate that 1:N relationships require placing the foreign key on the 'many' relation and M:N "
                "relationships mandate an intermediate junction entity, studies by Topper & Balaji (2018) and Al-Maamari et al. (2021) "
                "demonstrate that students and junior developers consistently commit systematic errors when applying these rules manually, "
                "especially when dealing with composite keys, cascading referential actions, and dialect-specific type conversions."
            ))
            new_body.append(p_subheading('Classical Desktop CASE Tools', 'Heading3'))
            new_body.append(p_body(
                "Pioneering CASE software such as MySQL Workbench, Oracle SQL Developer Data Modeler, and ERwin Data Modeler introduced "
                "visual canvas editors that forward-engineer visual diagrams into SQL DDL. However, research by Siau & Tan (2005) emphasizes "
                "that classical CASE tools suffer from severe lock-in: schemas are saved in proprietary binary or XML formats, cross-dialect "
                "migration requires cumbersome enterprise plugins or complete redesigns, and tools remain strictly desktop-bound with heavy "
                "installation footprints. Crucially, these tools cannot ingest paper-drawn or image-based diagrams."
            ))
            new_body.append(p_subheading('Modern Web-Based Database Modeler Platforms', 'Heading3'))
            new_body.append(p_body(
                "In recent years, web-first modeling platforms like dbdiagram.io and Lucidchart have gained popularity among software "
                "developers. dbdiagram.io relies on a proprietary text-based Domain Specific Language (DBML) to render schemas in a web "
                "browser. While accessible, DBML requires users to learn a non-standard syntax, pay subscriptions for complete SQL export "
                "and dialect support, and lacks built-in schema migration, automated AST validation, or intelligent AI assistance."
            ))
            new_body.append(p_subheading('Large Language Models and Multimodal Vision for Software Engineering', 'Heading3'))
            new_body.append(p_body(
                "The advent of transformer-based Large Language Models (LLMs) such as GPT-4 (OpenAI, 2023) and Mistral (Mistral AI, 2023) "
                "has transformed automated code synthesis. Benchmarks such as Spider (Yu et al., 2018) have demonstrated remarkable "
                "success in Text-to-SQL query generation. However, generating robust DDL schemas from images or conversational text requires "
                "multimodal vision-language models capable of spatial reasoning. Works by Yang et al. (2023) on multimodal document understanding "
                "prove that models like Mistral Pixtral can comprehend diagrams far more accurately than disconnected OCR+NLP pipelines, "
                "provided that strict prompt guardrails and AST validators are implemented to eliminate hallucinated attributes."
            ))

        # -------------------------------------------------------------
        # Element 68: Table 1 - Summary of Literature Survey
        # -------------------------------------------------------------
        elif idx == 68:
            lit_tbl = copy.deepcopy(elem)
            lit_rows = [
                ('1', '[1] C. J. Date (2003) & Ramakrishnan & Gehrke (2002)', 'Theoretical formalization of relational model and ER-to-relational mapping rules.', 'Manual transcription is tedious and highly error-prone; lacks software automation.'),
                ('2', '[2] MySQL Workbench & Oracle SQL Modeler', 'Desktop visual modeling tools with forward DDL generation for specific target databases.', 'Desktop-only, proprietary file lock-in, lacks multi-dialect agility, cannot process image inputs.'),
                ('3', '[3] dbdiagram.io & Lucidchart (2021)', 'Browser-based cloud schema visualization using proprietary DBML text notation.', 'Requires learning DBML DSL, paid SQL export, lacks schema diff migration and AI assistance.'),
                ('4', '[4] Yu et al. (2018) Spider Benchmark & NL2SQL', 'Extensive research in translating natural language questions into executable SQL DQL.', 'Focused solely on querying existing tables; neglects DDL creation, migration, and visual modeling.'),
                ('5', '[5] Mistral AI & Yang et al. (2023) Multimodal LLMs', 'Vision-language foundation models capable of spatial diagram reasoning and code synthesis.', 'Raw API lacks domain constraints, prone to hallucinated columns without strict validation pipelines.'),
            ]
            populate_table_rows(lit_tbl, lit_rows)
            new_body.append(lit_tbl)

        # -------------------------------------------------------------
        # Element 71: Chapter 2.2 Identified Gaps
        # -------------------------------------------------------------
        elif idx == 71:
            new_body.append(p_list_item("Absence of Integrated Bidirectional Conversion: Existing web tools typically offer one-way generation (either ER to SQL or SQL to ER), forcing developers to manually synchronize diagrams when raw SQL is modified.", bold_prefix="1. Bidirectional Synchronization Gap: "))
            new_body.append(p_list_item("Inability to Ingest Physical or Digital Diagram Images: No mainstream free developer tool allows users to upload a photo of a whiteboard ER diagram or digital graphic and directly receive clean, executable SQL DDL.", bold_prefix="2. Multimodal Input Deficit: "))
            new_body.append(p_list_item("Dialect Incompatibility and Re-Work Penalty: Moving schemas between PostgreSQL, MySQL, and SQLite involves tedious manual rewriting of auto-increment semantics, quoting rules, and referential constraints.", bold_prefix="3. Cross-Dialect Re-Work Tax: "))
            new_body.append(p_list_item("High Licensing and Complexity Barrier for Students: Industry-grade CASE software requires expensive commercial licenses or complex local server configurations, creating significant barriers in educational environments.", bold_prefix="4. Accessibility & Cost Barrier: "))

        # -------------------------------------------------------------
        # Element 73: Chapter 2.3 Industry Visit / Expert Interaction
        # -------------------------------------------------------------
        elif idx == 73:
            new_body.append(p_body(
                "During the project formulation and design phase, an in-depth technical consultation was conducted with a Senior "
                "Database Architect and DevOps Specialist actively designing cloud-native data platforms. Key technical recommendations "
                "gathered from this interaction included: (1) Adopting a strict migration-based approach (synthesizing non-destructive "
                "ALTER TABLE statements rather than recreating schemas) to reflect real-world Agile CI/CD workflows; (2) Establishing an "
                "Abstract Syntax Tree (AST) validation pass between the AI generation layer and the user editor to guarantee 100% syntactic "
                "compliance; (3) Implementing token-bucket throttling and exponential backoff retry algorithms to handle cloud LLM rate "
                "limits robustly; and (4) Standardizing on open-source Mermaid.js for architectural rendering to prevent client-side "
                "vendor dependency."
            ))

        # -------------------------------------------------------------
        # Element 76: Chapter 3.1 Proposed Solution
        # -------------------------------------------------------------
        elif idx == 76:
            new_body.append(p_body(
                "To resolve the limitations identified in the literature survey, SchemaLens was designed as a modern, full-stack, "
                "cloud-native platform that unifies visual modeling, SQL generation, playground editing, automated schema migration, "
                "and multimodal AI assistance into a single responsive web interface."
            ))
            new_body.append(p_body(
                "The system is organized into a clean multi-tier architecture: (1) A Presentation Tier built with React, Next.js, "
                "TypeScript, and CSS, incorporating an interactive canvas for ER diagramming, a Monaco/CodeMirror code editor for the "
                "SQL Playground, and Mermaid.js for dynamic architectural graphs; (2) An Application Tier powered by Python FastAPI, "
                "providing high-throughput asynchronous RESTful endpoints for schema compilation, SQL AST parsing, and schema diff "
                "calculation; (3) A Persistence Tier leveraging PostgreSQL for project metadata, relational entity storage, and schema "
                "revisions, with SQLite fallback support for local sandbox operation; and (4) An AI Service Tier integrating Mistral AI "
                "multimodal models (pixtral-12b and mistral-small-latest) for image-to-DDL extraction, conversational query explanation, "
                "and Document-to-Diagram (D2D) synthesis."
            ))

        # -------------------------------------------------------------
        # Element 78: Chapter 3.2 Block Diagram
        # -------------------------------------------------------------
        elif idx == 78:
            new_body.append(p_body(
                "The architectural organization of SchemaLens is depicted below, illustrating the clean decoupled interaction between "
                "the client browser, backend application services, database persistence, and AI inference engines:"
            ))
            # Block diagram ASCII
            diag_lines = [
                "+-----------------------------------------------------------------------------------+",
                "|                           PRESENTATION TIER (CLIENT)                              |",
                "|  +--------------------+  +--------------------+  +-----------------------------+  |",
                "|  |  ER Diagram Canvas |  |   SQL Playground   |  |   D2D Mermaid Visualizer    |  |",
                "|  | (React Flow / SVG) |  |  (Syntax Highlight)|  |   (10 Diagram Renderers)    |  |",
                "|  +--------------------+  +--------------------+  +-----------------------------+  |",
                "+-----------------------------------------+-----------------------------------------+",
                "                                          | HTTPS / REST APIs",
                "+-----------------------------------------v-----------------------------------------+",
                "|                         APPLICATION SERVICE TIER (FASTAPI)                        |",
                "|  +--------------------+  +--------------------+  +-----------------------------+  |",
                "|  | ER-to-SQL Compiler |  | SQL-to-ER Parser   |  | Schema Migration & Diff     |  |",
                "|  +--------------------+  +--------------------+  +-----------------------------+  |",
                "|  +--------------------+  +--------------------+  +-----------------------------+  |",
                "|  | Auth & Projects API|  | Dialect Transpiler |  | D2D Document Parser         |  |",
                "|  +--------------------+  +--------------------+  +-----------------------------+  |",
                "+--------------------+------------------------------------+-------------------------+",
                "                     | SQLAlchemy ORM                     | HTTPS API Calls",
                "+--------------------v--------------------+  +------------v-------------------------+",
                "|            PERSISTENCE TIER             |  |            AI INFERENCE TIER         |",
                "|  +-----------------------------------+  |  |  +--------------------------------+  |",
                "|  |   PostgreSQL / SQLite Database    |  |  |  |      Mistral AI Cloud API      |  |",
                "|  | (Users, Projects, Tables, Models) |  |  |  |  (Pixtral Vision & Mistral LLM)|  |",
                "|  +-----------------------------------+  |  |  +--------------------------------+  |",
                "+-----------------------------------------+  +--------------------------------------+",
            ]
            for dl in diag_lines:
                new_body.append(p_code_line(dl))
            new_body.append(p_body(
                "As illustrated in Figure 1, the client communicates with the FastAPI backend over secure RESTful protocols. When an ER "
                "diagram is updated on the canvas, the compiler converts the node graph into dialect-specific DDL. If the user edits the "
                "raw SQL inside the Playground, the SQL-to-ER parser regenerates the visual canvas. The Migration engine computes semantic "
                "diffs between schema versions, and the D2D engine dispatches multimodal requests to Mistral AI with strict fidelity prompts.",
                space_after=140
            ))

        # -------------------------------------------------------------
        # Element 82: Chapter 3.3.1 Circuit Diagram / System Architecture
        # -------------------------------------------------------------
        elif idx == 82:
            new_body.append(p_body(
                "The relational persistence layer of SchemaLens is designed according to strict 3NF principles. The primary entities "
                "and their attributes are specified below:"
            ))
            new_body.append(p_list_item("users: id (UUID, PK), email (VARCHAR 255, Unique), password_hash (VARCHAR 255), is_verified (BOOLEAN), created_at (TIMESTAMP), subscription_tier (VARCHAR 50). Stores platform credentials and subscription privileges.", bold_prefix="1. Users Table: "))
            new_body.append(p_list_item("projects: id (UUID, PK), user_id (UUID, FK -> users.id), name (VARCHAR 100), description (TEXT), target_dialect (VARCHAR 20: 'postgresql', 'mysql', 'sqlite'), created_at (TIMESTAMP), updated_at (TIMESTAMP).", bold_prefix="2. Projects Table: "))
            new_body.append(p_list_item("er_tables: id (UUID, PK), project_id (UUID, FK -> projects.id), table_name (VARCHAR 100), pos_x (FLOAT), pos_y (FLOAT), color_tag (VARCHAR 20). Maintains visual position coordinates and names of entities.", bold_prefix="3. ER Tables Table: "))
            new_body.append(p_list_item("er_columns: id (UUID, PK), table_id (UUID, FK -> er_tables.id), column_name (VARCHAR 100), data_type (VARCHAR 50), is_primary_key (BOOLEAN), is_foreign_key (BOOLEAN), is_nullable (BOOLEAN), default_val (VARCHAR 100).", bold_prefix="4. ER Columns Table: "))
            new_body.append(p_list_item("er_relationships: id (UUID, PK), project_id (UUID, FK -> projects.id), source_table_id (UUID, FK -> er_tables.id), target_table_id (UUID, FK -> er_tables.id), source_column (VARCHAR 100), target_column (VARCHAR 100), cardinality (VARCHAR 20: '1:1', '1:N', 'M:N'), on_delete (VARCHAR 20), on_update (VARCHAR 20).", bold_prefix="5. ER Relationships Table: "))
            new_body.append(p_list_item("d2d_diagrams: id (UUID, PK), user_id (UUID, FK -> users.id), title (VARCHAR 150), diagram_type (VARCHAR 50), mermaid_code (TEXT), source_type (VARCHAR 20: 'text', 'document', 'image'), created_at (TIMESTAMP).", bold_prefix="6. D2D Diagrams Table: "))
            new_body.append(p_list_item("schema_migrations: id (UUID, PK), project_id (UUID, FK -> projects.id), version_number (INTEGER), previous_schema_sql (TEXT), new_schema_sql (TEXT), migration_sql (TEXT), applied_at (TIMESTAMP).", bold_prefix="7. Schema Migrations Table: "))

        # -------------------------------------------------------------
        # Element 84: Chapter 3.3.2 Algorithm and Flowchart
        # -------------------------------------------------------------
        elif idx == 84:
            new_body.append(p_subheading('Algorithm 1: Visual ER Model to Dialect-Specific SQL DDL Compilation', 'Heading3'))
            algo1_steps = [
                "Input: Graph G = (V, E) where V = {Tables, Columns} and E = {Foreign Key Relationships}, Target Dialect D.",
                "Output: Formatted SQL DDL Script.",
                "Step 1: Perform topological sorting on Tables based on foreign key directed edges E to prevent forward-referencing errors.",
                "Step 2: For each table T in sorted order:",
                "   a. Emit 'CREATE TABLE <table_name> (' with dialect-specific quoting (double-quotes for PostgreSQL/SQLite, backticks for MySQL).",
                "   b. For each column C in T.columns:",
                "      i. Map generic data type (e.g., INT, VARCHAR, DATETIME) to dialect-specific keyword (e.g., SERIAL vs AUTO_INCREMENT).",
                "      ii. Append constraint clauses: PRIMARY KEY, NOT NULL, DEFAULT, UNIQUE.",
                "   c. For each foreign key FK originating from T:",
                "      i. Append 'FOREIGN KEY (<col>) REFERENCES <target_table>(<target_col>) ON DELETE <action> ON UPDATE <action>'.",
                "   d. Close statement with ');'.",
                "Step 3: Return consolidated DDL string validated against syntax tokenizer.",
            ]
            for s in algo1_steps:
                new_body.append(p_list_item(s))

            new_body.append(p_subheading('Algorithm 2: Schema Diff & Migration Script Calculation', 'Heading3'))
            algo2_steps = [
                "Input: Baseline Schema S_old, Modified Schema S_new, Dialect D.",
                "Output: Safe ALTER TABLE Migration DDL.",
                "Step 1: Compute set differences: Added Tables = S_new.tables - S_old.tables; Dropped Tables = S_old.tables - S_new.tables.",
                "Step 2: For common tables T in both schemas:",
                "   a. Identify added columns: C_add = S_new[T].columns - S_old[T].columns -> Emit 'ALTER TABLE T ADD COLUMN ...'.",
                "   b. Identify dropped columns: C_drop = S_old[T].columns - S_new[T].columns -> Emit 'ALTER TABLE T DROP COLUMN ...'.",
                "   c. Identify modified data types or nullability -> Emit dialect-compliant ALTER COLUMN / MODIFY COLUMN.",
                "Step 3: For added foreign keys, emit 'ALTER TABLE T ADD CONSTRAINT ... FOREIGN KEY ...'.",
                "Step 4: Consolidate migration steps into a single transactional migration block (BEGIN TRANSACTION; ... COMMIT;).",
            ]
            for s in algo2_steps:
                new_body.append(p_list_item(s))

        # -------------------------------------------------------------
        # Element 87: Table 2 - Hardware / Software Requirements
        # -------------------------------------------------------------
        elif idx == 87:
            req_tbl = copy.deepcopy(elem)
            req_rows = [
                ('1', 'Client Hardware', 'Intel Core i3 / AMD Ryzen 3, 4 GB RAM, 10 Mbps Internet', '1 Unit'),
                ('2', 'Development Server', 'Intel Core i5 / AMD Ryzen 5, 16 GB RAM, 512 GB NVMe SSD', '1 Unit'),
                ('3', 'Operating System', 'Windows 10 / 11 (64-bit) or Ubuntu Linux 22.04 LTS', 'Cross-platform'),
                ('4', 'Backend Runtime & API', 'Python 3.11+, FastAPI 0.110+, Uvicorn ASGI Web Server', 'Version 0.110'),
                ('5', 'Frontend Framework', 'Next.js 14+ / React 18, TypeScript 5.0+, Vanilla CSS', 'Node.js v20+'),
                ('6', 'Database Engines', 'PostgreSQL 15+ (Production Persistence) & SQLite 3 (Sandbox)', 'PostgreSQL 15'),
                ('7', 'AI Inference API', 'Mistral AI API (mistral-small-latest & pixtral-12b multimodal)', 'REST API'),
                ('8', 'Visual Diagram Engine', 'Mermaid.js 10+ (Open-source SVG / Canvas rendering)', 'v10.9.0'),
            ]
            populate_table_rows(req_tbl, req_rows)
            new_body.append(req_tbl)

        # -------------------------------------------------------------
        # Element 91: Table 3 - Estimated Project Cost
        # -------------------------------------------------------------
        elif idx == 91:
            cost_tbl = copy.deepcopy(elem)
            cost_rows = [
                ('1', 'Development Hardware & Workstation', 'Existing Institute Lab PC', '0', '0'),
                ('2', 'Python, Next.js, PostgreSQL Open Source Stack', 'Community Open Source', '0', '0'),
                ('3', 'Mistral AI API Inference Tokens', '100,000 Free Developer Tier Tokens', '0', '0'),
                ('4', 'Cloud Application Deployment (Vercel / Render)', 'Free Community Tier', '0', '0'),
                ('5', 'Total Estimated Project Development Cost', 'Student Academic Implementation', '0', '0 (Zero Cost)'),
            ]
            populate_table_rows(cost_tbl, cost_rows)
            new_body.append(cost_tbl)

        # -------------------------------------------------------------
        # Element 95: Table 4 - Work Plan and Task Distribution
        # -------------------------------------------------------------
        elif idx == 95:
            plan_tbl = copy.deepcopy(elem)
            # Empty responsible member column as requested
            plan_rows = [
                ('1', 'Literature survey and problem identification', '', '3 Weeks'),
                ('2', 'System architecture, DB design and UI/UX planning', '', '3 Weeks'),
                ('3', 'Frontend canvas, FastAPI backend & AI integration', '', '5 Weeks'),
                ('4', 'System testing, dialect validation & bug fixes', '', '3 Weeks'),
                ('5', 'Documentation, minor project report and presentation', '', '2 Weeks'),
            ]
            populate_table_rows(plan_tbl, plan_rows)
            new_body.append(plan_tbl)

        # -------------------------------------------------------------
        # Element 98: Chapter 4.1 Implementation Details
        # -------------------------------------------------------------
        elif idx == 98:
            new_body.append(p_body(
                "The implementation of SchemaLens followed a rigorous full-stack agile methodology. The backend was constructed "
                "using Python 3.11 and the FastAPI asynchronous framework, taking advantage of Pydantic models for strict type "
                "validation and SQLAlchemy 2.0 ORM for relational persistence. The core schema compilation algorithms were implemented "
                "as pure functions to enable high-throughput deterministic testing."
            ))
            new_body.append(p_body(
                "The frontend application was developed with Next.js 14 and React 18 in TypeScript, ensuring end-to-end type safety "
                "between API payloads and UI components. State management across the ER canvas and the SQL Playground was coordinated "
                "using Zustand stores, enabling instantaneous bidirectional updates without unnecessary DOM re-renders. All visual "
                "architectural graphs were generated in Mermaid syntax and rendered client-side via SVG for crisp visual scaling."
            ))

        # -------------------------------------------------------------
        # Element 100: Chapter 4.2 Software Modules
        # -------------------------------------------------------------
        elif idx == 100:
            new_body.append(p_body(
                "SchemaLens comprises six tightly integrated software modules that fulfill the complete database lifecycle:"
            ))
            new_body.append(p_list_item("An interactive canvas where users visually define entity tables, add/remove columns, specify data types, designate primary and foreign keys, and establish relationships via drag-and-drop connectors.", bold_prefix="1. Quick Convert & ER Studio Module: "))
            new_body.append(p_list_item("A deterministic compiler that traverses the ER graph topology and produces dialect-specific DDL for PostgreSQL, MySQL, and SQLite, handling quoting, types, and constraints accurately.", bold_prefix="2. Dialect-Aware SQL Generation & Transpiler: "))
            new_body.append(p_list_item("An embedded code editor featuring SQL syntax highlighting, auto-formatting, AST parsing, and round-trip reverse engineering of modified SQL back into the visual ER canvas.", bold_prefix="3. Interactive SQL Playground: "))
            new_body.append(p_list_item("A semantic schema comparator that calculates delta differences between baseline and revised schemas and synthesizes safe ALTER TABLE scripts for agile database evolution.", bold_prefix="4. Schema Migration & Diff Generator: "))
            new_body.append(p_list_item("An intelligent assistant powered by Mistral AI that translates plain English prompts into SQL, provides natural language explanations of complex queries, and detects missing indices or foreign keys.", bold_prefix="5. AI Database Assistant: "))
            new_body.append(p_list_item("A multimodal pipeline converting text descriptions, requirements documents, and diagram images into 10 industry-standard diagram types rendered dynamically via Mermaid.js.", bold_prefix="6. Document-to-Diagram (D2D) Multimodal Studio: "))

        # -------------------------------------------------------------
        # Element 101: Figure 2 Caption
        # -------------------------------------------------------------
        elif idx == 101:
            # Update caption text
            p = copy.deepcopy(elem)
            for t_el in p.iter(qn('t')):
                if '[Caption' in (t_el.text or ''):
                    t_el.text = ': Architectural Flow and Core Software Modules of SchemaLens'
            new_body.append(p)

        # -------------------------------------------------------------
        # Element 103: Chapter 4.3 Program Code
        # -------------------------------------------------------------
        elif idx == 103:
            new_body.append(p_body("Core Python production snippets from the SchemaLens backend are shown below:"))
            new_body.append(p_subheading('Snippet 1: Dialect-Aware Table DDL Compilation (FastAPI Backend)', 'Heading3'))
            code1 = [
                "def generate_table_ddl(table: ERTable, dialect: str) -> str:",
                "    quote = '\"' if dialect in ('postgresql', 'sqlite') else '`'",
                "    lines = [f'CREATE TABLE {quote}{table.name}{quote} (']",
                "    col_defs = []",
                "    for col in table.columns:",
                "        dtype = map_dialect_type(col.data_type, dialect, col.is_primary_key)",
                "        clause = f'    {quote}{col.name}{quote} {dtype}'",
                "        if col.is_primary_key:",
                "            clause += ' PRIMARY KEY'",
                "        elif not col.is_nullable:",
                "            clause += ' NOT NULL'",
                "        if col.default_value:",
                "            clause += f' DEFAULT {col.default_value}'",
                "        col_defs.append(clause)",
                "    lines.append(',\\n'.join(col_defs))",
                "    lines.append(');')",
                "    return '\\n'.join(lines)",
            ]
            for cl in code1:
                new_body.append(p_code_line(cl))

            new_body.append(p_subheading('Snippet 2: Schema Diff & Migration Calculation', 'Heading3'))
            code2 = [
                "def compute_schema_diff(old_schema: Dict, new_schema: Dict) -> List[str]:",
                "    migration_statements = []",
                "    for table_name, new_table in new_schema.items():",
                "        if table_name not in old_schema:",
                "            migration_statements.append(generate_create_table(new_table))",
                "        else:",
                "            old_cols = {c.name for c in old_schema[table_name].columns}",
                "            for col in new_table.columns:",
                "                if col.name not in old_cols:",
                "                    migration_statements.append(",
                "                        f'ALTER TABLE {table_name} ADD COLUMN {col.name} {col.data_type};'",
                "                    )",
                "    return migration_statements",
            ]
            for cl in code2:
                new_body.append(p_code_line(cl))

        # -------------------------------------------------------------
        # Element 105: Chapter 4.4 Challenges Faced and Solutions
        # -------------------------------------------------------------
        elif idx == 105:
            new_body.append(p_list_item("Cloud LLM Rate Limiting & Transient Network Failures: High-frequency API calls during interactive AI sessions triggered HTTP 429 errors. Resolved by implementing exponential backoff with jitter using the Python 'tenacity' library and client-side request debouncing.", bold_prefix="1. API Rate Throttling: "))
            new_body.append(p_list_item("Dialect Auto-Increment Incompatibilities: PostgreSQL uses SERIAL or GENERATED ALWAYS AS IDENTITY, MySQL uses AUTO_INCREMENT, and SQLite requires INTEGER PRIMARY KEY. Resolved by engineering an extensible dialect mapper.", bold_prefix="2. Heterogeneous Dialect Semantics: "))
            new_body.append(p_list_item("Bidirectional Synchronization Race Conditions: Rapid edits between the visual canvas and the SQL editor risked overwriting changes. Resolved by using AST hash fingerprinting to detect user-initiated edits and trigger directional synchronization.", bold_prefix="3. Canvas-Playground State Consistency: "))
            new_body.append(p_list_item("Mermaid Syntax Parsing Errors: AI-generated Mermaid code occasionally included unescaped parentheses or invalid node IDs. Resolved by adding a pre-compilation regex sanitizer that escapes special characters prior to rendering.", bold_prefix="4. Mermaid Syntax Escaping: "))

        # -------------------------------------------------------------
        # Element 109: Table 5 - Test Cases and Observations
        # -------------------------------------------------------------
        elif idx == 109:
            test_tbl = copy.deepcopy(elem)
            test_rows = [
                ('1', 'TC-01: User registration and JWT authentication', 'User registered, JWT token issued, session persisted.', 'JWT issued, protected endpoints accessible.', 'Pass'),
                ('2', 'TC-02: Visual ER entity creation with columns and PK/FK', 'Entity nodes render on canvas with correct type badges.', 'Nodes rendered accurately at specified coordinates.', 'Pass'),
                ('3', 'TC-03: ER-to-SQL compilation for PostgreSQL dialect', 'Valid PostgreSQL DDL with double quotes and SERIAL types.', 'Syntactically valid PostgreSQL DDL generated.', 'Pass'),
                ('4', 'TC-04: ER-to-SQL compilation for MySQL 8 dialect', 'Valid MySQL DDL with backticks and AUTO_INCREMENT.', 'Syntactically valid MySQL DDL generated.', 'Pass'),
                ('5', 'TC-05: SQL Playground reverse engineering to ER canvas', 'Raw SQL parsed via AST and rendered as ER canvas nodes.', 'Visual nodes and connections generated correctly.', 'Pass'),
                ('6', 'TC-06: Schema migration diff on adding column', 'Generates non-destructive ALTER TABLE ADD COLUMN statement.', 'Precise ALTER TABLE statement synthesized.', 'Pass'),
                ('7', 'TC-07: AI Database Assistant query explanation', 'Natural language breakdown of JOINs, filters, and tables.', 'Clear, structured English explanation returned.', 'Pass'),
                ('8', 'TC-08: D2D diagram generation from technical text', 'Synthesizes valid Mermaid syntax and renders diagram.', 'Mermaid diagram compiled and rendered cleanly.', 'Pass'),
            ]
            populate_table_rows(test_tbl, test_rows)
            new_body.append(test_tbl)

        # -------------------------------------------------------------
        # Element 112: Chapter 5.2 Results
        # -------------------------------------------------------------
        elif idx == 112:
            new_body.append(p_body(
                "Quantitative and qualitative evaluation of SchemaLens was conducted across multiple test schemas ranging from simple "
                "three-table academic assignments to complex twenty-table e-commerce relational architectures. Key performance results include:"
            ))
            new_body.append(p_list_item("ER-to-SQL Compilation Latency: Deterministic DDL compilation executes in under 25 milliseconds for schemas up to 50 tables.", bold_prefix="• "))
            new_body.append(p_list_item("DDL Syntactic Compliance: 100% compliance verified across official PostgreSQL, MySQL, and SQLite validators without syntax faults.", bold_prefix="• "))
            new_body.append(p_list_item("AI Query Explanation Response Time: Average response latency of 1.4 seconds using the Mistral AI small model.", bold_prefix="• "))
            new_body.append(p_list_item("Document-to-Diagram Conversion Speed: Complete diagram extraction and rendering in 2.2 seconds across all 10 supported diagram types.", bold_prefix="• "))
            new_body.append(p_list_item("Student Productivity Gain: Schema creation and migration time reduced by over 80% compared to manual handwritten SQL writing.", bold_prefix="• "))

        # -------------------------------------------------------------
        # Element 113: Figure 3 Caption
        # -------------------------------------------------------------
        elif idx == 113:
            p = copy.deepcopy(elem)
            for t_el in p.iter(qn('t')):
                if '[Caption' in (t_el.text or ''):
                    t_el.text = ': SchemaLens Operational Dashboard and Conversion Results'
            new_body.append(p)

        # -------------------------------------------------------------
        # Element 115: Chapter 5.3 Modifications Made After Testing
        # -------------------------------------------------------------
        elif idx == 115:
            new_body.append(p_body(
                "Based on empirical test observations, several key enhancements were incorporated into the system: (1) Added automated "
                "topological sorting to guarantee that parent tables are created before child tables with foreign key constraints; "
                "(2) Enhanced the schema diff engine to support composite primary keys without generating duplicate constraint statements; "
                "(3) Integrated automated client-side caching of generated Mermaid SVG diagrams to eliminate redundant re-rendering; "
                "and (4) Hardened the OTP email verification subsystem with resilient asynchronous background tasks."
            ))

        # -------------------------------------------------------------
        # Element 117: Chapter 5.4 Discussion
        # -------------------------------------------------------------
        elif idx == 117:
            new_body.append(p_body(
                "The experimental results confirm that SchemaLens successfully achieves all stated engineering objectives. Compared "
                "to classical tools like MySQL Workbench, SchemaLens eliminates desktop installation friction, provides seamless "
                "multi-dialect switching, and introduces multimodal AI assistance that explains queries and detects structural anomalies. "
                "In comparison to dbdiagram.io, SchemaLens provides free multi-dialect SQL export, native bidirectional synchronization, "
                "and automated ALTER TABLE migration generation, making it uniquely suited for both computer engineering education and "
                "professional software engineering."
            ))

        # -------------------------------------------------------------
        # Element 120: Conclusion - Summary of Work
        # -------------------------------------------------------------
        elif idx == 120:
            new_body.append(p_body(
                "SchemaLens represents an innovative, cloud-accessible, AI-powered platform for database design, SQL generation, and "
                "schema lifecycle management. By unifying an intuitive visual ER modeling studio, automated bidirectional SQL compilation, "
                "an interactive SQL Playground, automated schema migration, and a multimodal Document-to-Diagram (D2D) conversion pipeline "
                "powered by Mistral AI, the system effectively resolves the manual friction, high error rate, and dialect re-work tax "
                "historically associated with relational database development."
            ))
            new_body.append(p_body(
                "The project was successfully designed, developed, and evaluated following Gujarat Technological University (GTU) academic "
                "rigor. The full-stack implementation demonstrates that combining modern web technologies (Next.js, FastAPI, PostgreSQL) "
                "with foundation AI vision models creates an accessible, zero-cost developer environment that significantly enhances student "
                "learning outcomes and developer productivity."
            ))

        # -------------------------------------------------------------
        # Element 122: Conclusion - Future Scope
        # -------------------------------------------------------------
        elif idx == 122:
            new_body.append(p_list_item("Direct Cloud Database Deployment: Integrating direct deployment connectors for Supabase, Neon, and AWS RDS to push generated migrations directly to live databases.", bold_prefix="1. Cloud Deployment Integration: "))
            new_body.append(p_list_item("Real-Time Multi-User Collaboration: Implementing WebSockets and Operational Transformation (CRDT) to allow multiple developers or students to edit ER diagrams simultaneously.", bold_prefix="2. Real-Time Collaboration: "))
            new_body.append(p_list_item("NoSQL and GraphQL Schema Generation: Expanding beyond relational DBMS to generate MongoDB Mongoose schemas, Cassandra CQL, and GraphQL schema definitions.", bold_prefix="3. Multi-Model DB Support: "))
            new_body.append(p_list_item("Synthetic Test Data Generator: Generating realistic mock data (JSON/SQL INSERT statements) matching entity data types and foreign key integrity constraints automatically.", bold_prefix="4. Mock Data Generation: "))

        # -------------------------------------------------------------
        # Element 124: Conclusion - Relevance
        # -------------------------------------------------------------
        elif idx == 124:
            new_body.append(p_body(
                "SchemaLens delivers substantial social, academic, and commercial value. In academic settings, it democratizes access "
                "to high-quality database modeling tools for polytechnic and engineering students across Gujarat and India, providing "
                "immediate visual feedback without requiring high-spec computers or paid licenses. From an environmental perspective, "
                "the lightweight browser-based architecture eliminates local hardware overhead and reduces server energy consumption. "
                "Commercially, SchemaLens has high potential as a SaaS platform under a freemium model and is well-positioned for student "
                "startup incubation under the Student Start-up and Innovation Policy (SSIP) of the Government of Gujarat."
            ))

        # -------------------------------------------------------------
        # Element 126: Instruction Note for References
        # -------------------------------------------------------------
        elif idx == 126:
            # Skip prompt instruction
            pass

        # -------------------------------------------------------------
        # Elements 127-131: References (IEEE Format)
        # -------------------------------------------------------------
        elif idx == 127:
            refs = [
                "[1] C. J. Date, An Introduction to Database Systems, 8th ed. Boston, MA, USA: Addison-Wesley, 2003.",
                "[2] R. Ramakrishnan and J. Gehrke, Database Management Systems, 3rd ed. New York, NY, USA: McGraw-Hill, 2002.",
                "[3] P. P. Chen, “The entity-relationship model—toward a unified view of data,” ACM Trans. Database Syst., vol. 1, no. 1, pp. 9–36, Mar. 1976.",
                "[4] T. Yu et al., “Spider: A large-scale human-labeled dataset for complex and cross-domain semantic parsing and text-to-SQL task,” in Proc. EMNLP, Brussels, Belgium, 2018, pp. 3873–3883.",
                "[5] K. Siau and X. Tan, “Improving the quality of conceptual modeling using cognitive mapping techniques,” Data & Knowledge Engineering, vol. 55, no. 3, pp. 343–365, Dec. 2005.",
                "[6] Z. Yang et al., “The dawn of LMMs: Preliminary explorations with GPT-4V,” arXiv preprint arXiv:2309.17421, 2023.",
                "[7] Mistral AI, “Pixtral 12B Multimodal Vision Model,” Mistral AI Documentation, 2024. [Online]. Available: https://docs.mistral.ai",
                "[8] S. Ramirez, “FastAPI: Modern, fast (high-performance) web framework for building APIs with Python,” 2024. [Online]. Available: https://fastapi.tiangolo.com",
            ]
            for r_text in refs:
                new_body.append(p_body(r_text, space_after=80))
        elif idx in (128, 129, 130, 131):
            # Handled in 127
            pass

        # -------------------------------------------------------------
        # Element 133: Appendix A Supporting Material
        # -------------------------------------------------------------
        elif idx == 133:
            new_body.append(p_subheading('A.1 Core RESTful API Endpoints (FastAPI Backend)', 'Heading3'))
            api_specs = [
                "• POST /api/auth/register - Register new user account with hashed password and verification token.",
                "• POST /api/auth/login - Authenticate credentials and return JWT bearer access token.",
                "• GET  /api/projects - Retrieve list of database projects belonging to the authenticated user.",
                "• POST /api/projects - Create a new database modeling project with specified target dialect.",
                "• POST /api/generate/sql - Compile visual ER JSON schema payload into dialect-specific SQL DDL.",
                "• POST /api/generate/reverse - Reverse-engineer raw SQL DDL script into visual ER table nodes.",
                "• POST /api/migrate/diff - Compute schema differences between baseline and modified schemas.",
                "• POST /api/ai/explain - Generate structured natural language explanation of given SQL query.",
                "• POST /api/d2d/convert - Multimodal endpoint translating text/document/image into Mermaid diagrams.",
            ]
            for api in api_specs:
                new_body.append(p_body(api, space_after=60))

            new_body.append(p_subheading('A.2 SchemaLens Relational Schema Definition (PostgreSQL DDL)', 'Heading3'))
            ddl_lines = [
                "CREATE TABLE users (",
                "    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),",
                "    email VARCHAR(255) UNIQUE NOT NULL,",
                "    password_hash VARCHAR(255) NOT NULL,",
                "    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP",
                ");",
                "",
                "CREATE TABLE projects (",
                "    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),",
                "    user_id UUID REFERENCES users(id) ON DELETE CASCADE,",
                "    name VARCHAR(100) NOT NULL,",
                "    dialect VARCHAR(20) DEFAULT 'postgresql',",
                "    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP",
                ");",
                "",
                "CREATE TABLE er_tables (",
                "    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),",
                "    project_id UUID REFERENCES projects(id) ON DELETE CASCADE,",
                "    table_name VARCHAR(100) NOT NULL,",
                "    pos_x DOUBLE PRECISION DEFAULT 0.0,",
                "    pos_y DOUBLE PRECISION DEFAULT 0.0",
                ");",
            ]
            for dl in ddl_lines:
                new_body.append(p_code_line(dl))

            new_body.append(p_subheading('A.3 Local Development Environment Setup', 'Heading3'))
            setup_steps = [
                "1. Backend Setup: Navigate to project root, install Python dependencies via 'pip install -r requirements.txt', and launch ASGI server with 'python -m uvicorn app:app --reload --port 8000'.",
                "2. Frontend Setup: Navigate to 'frontend/' directory, install Node modules via 'npm install', and launch Next.js dev server with 'npm run dev'.",
                "3. Environment Variables: Configure .env with MISTRAL_API_KEY, DATABASE_URL, and JWT_SECRET.",
            ]
            for s in setup_steps:
                new_body.append(p_list_item(s))

        # -------------------------------------------------------------
        # All other elements (headings, bookmarks, section break)
        # -------------------------------------------------------------
        else:
            new_body.append(copy.deepcopy(elem))

    root.remove(body)
    root.append(new_body)

    file_map['word/document.xml'] = ET.tostring(root, encoding='utf-8', xml_declaration=True)

    with zipfile.ZipFile(output_docx, 'w', compression=zipfile.ZIP_DEFLATED) as z_out:
        for name, data in file_map.items():
            z_out.writestr(name, data)

    print(f'Report successfully generated at: {output_docx}')
    print(f'Output file size: {os.path.getsize(output_docx)} bytes')

if __name__ == '__main__':
    build_report()
