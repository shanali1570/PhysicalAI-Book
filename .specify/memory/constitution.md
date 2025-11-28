# Panaversity Physical AI Textbook Project Constitution

## 1. Project Goal
To create a high-quality, AI-native technical textbook for the **"Physical AI & Humanoid Robotics"** course, complete with advanced AI features. The content must be structured exactly according to the provided "Course Details" (Modules and Weekly Breakdown).

## 2. Core Technology Stack
1.  **Book Framework:** Docusaurus
2.  **Deployment:** GitHub Pages
3.  **Code Generation/Development:** Spec-Kit Plus (Panaversity) using the **Claude Code Agent**
4.  **RAG Chatbot Frontend:** Embedded within Docusaurus (React/JavaScript)
5.  **RAG Chatbot Backend:** FastAPI
6.  **LLM/RAG Framework:** OpenAI Agents/ChatKit SDKs (primary tool for RAG and LLM calls)
7.  **Database (Vector):** Qdrant Cloud Free Tier
8.  **Database (Relational/User Data):** Neon Serverless Postgres
9.  **Authentication:** Better-Auth.com

## 3. Mandatory Deliverables (100 Points)

1.  **Book Content:** All chapters, modules, and weekly topics for the "Physical AI & Humanoid Robotics" course must be fully written, detailed, and structured in Docusaurus markdown format.
2.  **Deployment Pipeline:** A complete GitHub Actions workflow for building the Docusaurus site and deploying it to GitHub Pages.
3.  **RAG Chatbot System:**
    * **Functionality:** The chatbot must use RAG to answer questions based *only* on the book's content.
    * **Contextual RAG:** It must support answering questions based on text **selected** by the user on the page.
    * **Data Pipeline:** Implement a script to ingest the book's Docusaurus markdown content into Qdrant/Neon databases.

## 4. Bonus Deliverables (High Priority)

The agent must plan and implement the following to achieve maximum bonus points:

1.  **Reusable Intelligence (50 Bonus Points):** Create and utilize at least **two** Claude Code Subagents or Agent Skills to handle complex, repetitive tasks, such as:
    * *Skill 1:* `HardwareSpecAnalyzer` (for analyzing and updating the Hardware Requirements section).
    * *Skill 2:* `TechnicalContentFormatter` (for ensuring all code blocks, tables, and references adhere to Docusaurus best practices).
2.  **Authentication (50 Bonus Points):**
    * Implement **Signup and Signin** using **Better-Auth.com**.
    * The **Signup** process must include custom fields to ask users about their **software and hardware background**. This data must be stored in the **Neon Serverless Postgres** database.
3.  **Content Personalization (50 Bonus Points):**
    * For logged-in users, add a **"Personalize Content"** button at the start of each chapter.
    * This feature will use the user's stored **background information** (from Neon) to dynamically tailor or elaborate on the content (e.g., if the user has a strong C++ background, the AI can add a C++ perspective to a Python ROS 2 topic).
4.  **Urdu Translation (50 Bonus Points):**
    * For logged-in users, add a **"Translate to Urdu"** button at the start of each chapter.
    * This button must dynamically translate the current chapter's content into **Urdu** on the fly.

## 5. Course Content Constraint

The book structure and content must strictly follow the provided course details:

* **Modules:** 4 Modules (Robotic Nervous System, Digital Twin, AI-Robot Brain, VLA).
* **Weekly Breakdown:** 13 Weeks, covering all listed topics in each week.