import json
import re

local_raw = [

    # 1-130 LOCAL TRAINING PROGRAMMES (2027 Official Local Calendar)
    {
        "num": 1,
        "title": 'Public Sector Accounting Procedure and Standards',
        "category": 'Accounting and Financial Management',
        "fee": 390000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff, Finance, Audit and Procurement Departments.',
        "schedule": 'March 1–5 2027 (Ibafo), April 12–16 2027 (Ilorin), September 6–10 2027 (Abuja)'
    },
    {
        "num": 2,
        "title": 'Accounts Reconciliation Technique and Cash Management Strategies for Accounting and Financial Reporting Efficiency',
        "category": 'Accounting and Financial Management',
        "fee": 390000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff, Finance, Audit and Procurement Departments.',
        "schedule": 'March 8–12 2027 (Ilorin), April 12–16 2027 (Abuja), September 6–10 2027 (Ibafo)'
    },
    {
        "num": 3,
        "title": 'Finance for Non-Finance Staff',
        "category": 'Accounting and Financial Management',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff, Finance, Audit and Procurement Departments.',
        "schedule": 'April 12–16 2027 (Ilorin), July 19–23 2027 (Keffi), August 2–6 2027 (Abuja), October 11–15 2027 (Lagos)'
    },
    {
        "num": 4,
        "title": 'Public Sector Budgeting and Budget Reforms & Implementation Efficiency',
        "category": 'Accounting and Financial Management',
        "fee": 390000,
        "currency": "NGN",
        "target": 'Senior Management Staff, Finance, Audit and Procurement Departments.',
        "schedule": 'April 12–16 2027 (Ibafo), June 7–11 2027 (Abuja), October 4–8 2027 (Ilorin)'
    },
    {
        "num": 5,
        "title": 'Corporate Social Responsibility For the Private and Public Sectors (MDAs)',
        "category": 'Accounting and Financial Management',
        "fee": 390000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff, All Departments.',
        "schedule": 'March 8–12 2027 (Abuja), April 5–9 2027 (Ibafo), August 2–6 2027 (Ilorin)'
    },
    {
        "num": 6,
        "title": 'Financial Management Skills & Strategies in the Public Sector',
        "category": 'Accounting and Financial Management',
        "fee": 400000,
        "currency": "NGN",
        "target": 'All Staff.',
        "schedule": 'May 3–7 2027 (Keffi), August 9–13 2027 (Abuja), December 6–10 2027 (Lagos)'
    },
    {
        "num": 7,
        "title": 'Customer Relationship Management and Retention',
        "category": 'General Administration and Management',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'May 17–21 2027 (Ibafo), August 16–20 2027 (Abuja), October 4–8 2027 (Ilorin)'
    },
    {
        "num": 8,
        "title": "Translating Policies into Economic Transformation of Public and Private Sectors' Economy",
        "category": 'General Administration and Management',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'May 3–7 2027 (Abuja), August 2–6 2027 (Ilorin), November 1–5 2027 (Lagos)'
    },
    {
        "num": 9,
        "title": 'A Modern Approach to Procurement: A Strategic Perspective',
        "category": 'General Administration and Management',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff, Finance, Audit and Procurement Departments.',
        "schedule": 'July 5–9 2027 (Abuja), August 2–6 2027 (Ibafo), October 4–8 2027 (Ilorin)'
    },
    {
        "num": 10,
        "title": 'Middle Level Management Techniques: New Perspectives',
        "category": 'General Administration and Management',
        "fee": 390000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'May 3–7 2027 (Ibafo), July 5–9 2027 (Ilorin), October 18–22 2027 (Abuja), November 29–December 3 2027 (Keffi)'
    },
    {
        "num": 11,
        "title": 'Next Generation HR: Aligning HR to Strategy: Transforming Human Resources to Human Capital',
        "category": 'General Administration and Management',
        "fee": 400000,
        "currency": "NGN",
        "target": 'HR, Admin, Procurement, Senior & Middle Level Management Staff.',
        "schedule": 'April 19–23 2027 (Ibafo), July 5–9 2027 (Ilorin), October 11–15 2027 (Abuja)'
    },
    {
        "num": 12,
        "title": 'Ethical Standards and Organizational Development in the Public Service',
        "category": 'General Administration and Management',
        "fee": 450000,
        "currency": "NGN",
        "target": 'All Staff.',
        "schedule": 'July 12–16 2027 (Keffi), August 23–27 2027 (Abuja), October 11–15 2027 (Ilorin), November 29–December 3 2027 (Lagos)'
    },
    {
        "num": 13,
        "title": 'Improved Productivity Based on a Good Performance Culture',
        "category": 'General Administration and Management',
        "fee": 390000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff, All Departments.',
        "schedule": 'September 6–10 2027 (Abuja), October 11–15 2027 (Ibafo), November 22–26 2027 (Lagos)'
    },
    {
        "num": 14,
        "title": 'Pension Administration and Management Strategies',
        "category": 'General Administration and Management',
        "fee": 350000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff, All Departments.',
        "schedule": 'May 3–7 2027 (Ilorin), July 12–16 2027 (Abuja), October 18–22 2027 (Keffi)'
    },
    {
        "num": 15,
        "title": 'Building Strong Financial Management Strategies to Sustain Organisational Growth',
        "category": 'General Administration and Management',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff, Finance, Audit and Procurement Departments.',
        "schedule": 'April 12–16 2027 (Abuja), July 12–16 2027 (Ilorin), September 13–17 2027 (Ibafo), November 22–26 2027 (Lagos)'
    },
    {
        "num": 16,
        "title": 'Pre & Post Service Empowerment Training Programme (2 Weeks)',
        "category": 'General Administration and Management',
        "fee": 900000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'March 22–April 2 2027 (Ibafo), July 19–30 2027 (Keffi), November 1–12 2027 (Ilorin)'
    },
    {
        "num": 17,
        "title": 'Interpersonal Relationships Skills',
        "category": 'General Administration and Management',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'June 7–11 2027 (Abuja), August 16–20 2027 (Ilorin), October 18–22 2027 (Keffi), November 29–December 3 2027 (Lagos)'
    },
    {
        "num": 18,
        "title": 'Public and Private Sector Corporate Governance',
        "category": 'General Administration and Management',
        "fee": 390000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff, Finance, Audit and Procurement Departments.',
        "schedule": 'May 10–14 2027 (Ilorin), August 9–13 2027 (Abuja), September 13–17 2027 (Lagos)'
    },
    {
        "num": 19,
        "title": 'Public Sector Management: Making Reforms Effective',
        "category": 'General Administration and Management',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'July 12–16 2027 (Ilorin), September 13–17 2027 (Abuja), November 22–26 2027 (Lagos), November 29–December 3 2027 (Keffi)'
    },
    {
        "num": 20,
        "title": 'Strategic Leadership Through Technological Innovation Workshop',
        "category": 'General Administration and Management',
        "fee": 390000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'May 17–21 2027 (Abuja), August 23–27 2027 (Ibafo), October 4–8 2027 (Abuja)'
    },
    {
        "num": 21,
        "title": 'Leading High Performing Teams For Improved Productivity',
        "category": 'General Administration and Management',
        "fee": 395000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'July 12–16 2027 (Abuja), October 11–15 2027 (Lagos), November 1–5 2027 (Keffi), December 6–10 2027 (Ilorin)'
    },
    {
        "num": 22,
        "title": 'Preparing For Retirement from the Beginning',
        "category": 'General Administration and Management',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'May 3–7 2027 (Abuja), October 11–15 2027 (Ilorin), November 8–12 2027 (Lagos)'
    },
    {
        "num": 23,
        "title": 'Emerging Trends in Human Resources Management: Post Covid-19 Approaches',
        "category": 'General Administration and Management',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'May 3–7 2027 (Keffi), August 9–13 2027 (Ilorin), October 11–15 2027 (Abuja)'
    },
    {
        "num": 24,
        "title": 'Train-the-Trainers Workshop',
        "category": 'General Administration and Management',
        "fee": 800000,
        "currency": "NGN",
        "target": 'HR, Training and Admin Staff.',
        "schedule": 'March 15–19 2027 (Ilorin), September 6–10 2027 (Abuja), October 11–15 2027 (Ibafo)'
    },
    {
        "num": 25,
        "title": 'Emotional Intelligence and Productivity in Work Place',
        "category": 'General Administration and Management',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'July 12–16 2027 (Abuja), September 13–17 2027 (Keffi), November 1–5 2027 (Lagos), November 29–December 3 2027 (Abuja and Keffi)'
    },
    {
        "num": 26,
        "title": 'Emerging Trends in Board Room Management: Roles of Company Secretary and Board Effectiveness',
        "category": 'General Administration and Management',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Staff of CEO and ECs (SAs) Office and Commission Secretariat.',
        "schedule": 'July 5–9 2027 (Abuja), October 4–8 2027 (Ilorin), November 8–12 2027 (Lagos)'
    },
    {
        "num": 27,
        "title": 'Management of Virtual Business Models in the Private and Public Sectors: Future Prerequisite For Self-Employment',
        "category": 'General Administration and Management',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'May 17–21 2027 (Ilorin), September 20–24 2027 (Abuja)'
    },
    {
        "num": 28,
        "title": 'Developing Leadership Competencies for Improved Productivity',
        "category": 'General Administration and Management',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'June 21–25 2027 (Abuja), September 6–10 2027 (Lagos), November 8–12 2027 (Ilorin), December 6–10 2027 (Lagos)'
    },
    {
        "num": 29,
        "title": 'Effective Communication Skills for Staff in Public and Private Sectors',
        "category": 'General Administration and Management',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'May 31–June 4 2027 (Ilorin), August 16–20 2027 (Abuja), October 11–15 2027 (Lagos)'
    },
    {
        "num": 30,
        "title": 'Report Writing and Presentation Skills for Staff in the Public and Private Sector',
        "category": 'General Administration and Management',
        "fee": 400000,
        "currency": "NGN",
        "target": 'All Staff.',
        "schedule": 'July 19–23 2027 (Ilorin), October 18–22 2027 (Lagos), November 29–December 3 2027 (Abuja)'
    },
    {
        "num": 31,
        "title": 'Workshop on Office Ethics and Work-Life Balance for Staff',
        "category": 'General Administration and Management',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff, All Departments.',
        "schedule": 'June 21–25 2027 (Keffi), August 9–13 2027 (Lagos), October 25–29 2027 (Abuja), November 29–December 3 2027 (Ilorin)'
    },
    {
        "num": 32,
        "title": 'ICT Tools as Enabler For Improved Productivity in the Workplace',
        "category": 'General Administration and Management',
        "fee": 390000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff, All Departments.',
        "schedule": 'May 10–14 2027 (Ilorin), August 2–6 2027 (Lagos), October 4–8 2027 (Abuja)'
    },
    {
        "num": 33,
        "title": 'Regulatory and Operational Strategies for Telecom Executives',
        "category": 'Telecom & Utilities Regulation',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Board Members and Executive Management Staff.',
        "schedule": 'May 10–14 2027 (Ilorin), August 16–20 2027 (Abuja), October 11–15 2027 (Lagos)'
    },
    {
        "num": 34,
        "title": 'Next Generation Challenges & Opportunities for Telecom Senior Executives',
        "category": 'Telecom & Utilities Regulation',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'July 5–9 2027 (Ilorin), September 13–17 2027 (Abuja), October 18–22 2027 (Lagos)'
    },
    {
        "num": 35,
        "title": 'Effective Leadership and Corporate Governance For Directors & Senior Management Staff',
        "category": 'Telecom & Utilities Regulation',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Board Members, Executive and Senior Management Staff.',
        "schedule": 'April 19–23 2027 (Abuja), July 12–16 2027 (Ilorin), September 13–17 2027 (Abuja and Ibafo)'
    },
    {
        "num": 36,
        "title": 'Regulatory Compliance Monitoring and Enforcement in Telecom, Power, Pension and Basic Sectors of the Economy',
        "category": 'Telecom & Utilities Regulation',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'June 7–11 2027 (Ibafo), August 2–6 2027 (Ilorin), October 4–8 2027 (Abuja), December 6–10 2027 (Lagos)'
    },
    {
        "num": 37,
        "title": 'Economics of Regulation and Rates Determination For Utilities Management',
        "category": 'Telecom & Utilities Regulation',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'July 12–16 2027 (Abuja), November 8–12 2027 (Lagos)'
    },
    {
        "num": 38,
        "title": 'Regulations and Consumer Protection in the Nigerian Economy: Prospects and Challenges',
        "category": 'Telecom & Utilities Regulation',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Senior Management Staff.',
        "schedule": 'June 14–18 2027 (Abuja), August 9–13 2027 (Ilorin), September 13–17 2027 (Lagos), November 15–19 2027 (Abuja)'
    },
    {
        "num": 39,
        "title": 'Telecom For Beginners and Non-Engineers',
        "category": 'Telecom & Utilities Regulation',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'June 14–18 2027 (Abuja), August 16–20 2027 (Ilorin), October 18–22 2027 (Abuja), November 8–12 2027 (Lagos), November 29–December 3 2027 (Ilorin)'
    },
    {
        "num": 40,
        "title": 'Code of Practice Regulation For Regulators: Public and Private Sectors of the Nigerian Economy',
        "category": 'Telecom & Utilities Regulation',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'August 16–20 2027 (Ibafo), October 18–22 2027 (Abuja)'
    },
    {
        "num": 41,
        "title": 'Regulation and Protection Strategies in Telecom, Power and Other Utilities',
        "category": 'Telecom & Utilities Regulation',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'July 19–23 2027 (Ilorin), October 11–15 2027 (Abuja)'
    },
    {
        "num": 42,
        "title": 'Evaluation of Quality of Experience of Consumers – Feeling the Pulse',
        "category": 'Telecom & Utilities Regulation',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'July 12–16 2027 (Ilorin), August 16–20 2027 (Abuja), October 25–29 2027 (Lagos)'
    },
    {
        "num": 43,
        "title": 'Cyber Crime and Cyber Security: Prospects & Challenges',
        "category": 'Telecom & Utilities Regulation',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'July 19–23 2027 (Ilorin), September 13–17 2027 (Ibafo), October 11–15 2027 (Abuja), November 15–19 2027 (Lagos), December 6–10 2027 (Abuja)'
    },
    {
        "num": 44,
        "title": 'Capacity-Building Workshop on ICT Literacy and Security Awareness',
        "category": 'Telecom & Utilities Regulation',
        "fee": 450000,
        "currency": "NGN",
        "target": 'All Staff.',
        "schedule": 'July 12–16 2027 (Ilorin), August 9–13 2027 (Abuja), September 13–17 2027 (Lagos), November 1–5 2027 (Abuja), December 6–10 2027 (Lagos)'
    },
    {
        "num": 45,
        "title": 'Managing Consumer Expectations & Customer Retention',
        "category": 'Consumer Protection & Utilities',
        "fee": 390000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'August 16–20 2027 (Abuja), October 11–15 2027 (Lagos), November 8–12 2027 (Keffi)'
    },
    {
        "num": 46,
        "title": 'Customers Experience Management Workshop',
        "category": 'Consumer Protection & Utilities',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'July 5–9 2027 (Lagos), September 6–10 2027 (Abuja), October 18–22 2027 (Ilorin), November 22–26 2027 (Abuja)'
    },
    {
        "num": 47,
        "title": 'Telecom Installations and Radiation: Environmental Impact, Assessment and Quality',
        "category": 'Environmental Sustainability & Management',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'May 3–7 2027 (Ilorin), July 5–9 2027 (Abuja), September 13–17 2027 (Ibafo), October 25–29 2027 (Lagos)'
    },
    {
        "num": 48,
        "title": 'Global Environmental Change and Development Impact',
        "category": 'Environmental Sustainability & Management',
        "fee": 350000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff, Finance, Audit and Procurement Departments.',
        "schedule": 'March 15–19 2027 (Ilorin), August 9–13 2027 (Abuja), November 8–12 2027 (Abuja)'
    },
    {
        "num": 49,
        "title": 'Environmental Sustainability and Development Strategies',
        "category": 'Environmental Sustainability & Management',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'March 22–26 2027 (Ibafo), November 15–19 2027 (Ilorin)'
    },
    {
        "num": 50,
        "title": 'Environmental Protection Issues – Prospects and Challenges: Drought, Deforestation, Afforestation, Desert Encroachment, Water and Air Pollution, Oil Spillage, Erosion Control Mechanism',
        "category": 'Environmental Sustainability & Management',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'May 3–7 2027 (Ibafo), July 5–9 2027 (Abuja), September 6–10 2027 (Ilorin)'
    },
    {
        "num": 51,
        "title": 'Climate Change and Agricultural Development Strategies',
        "category": 'Environmental Sustainability & Management',
        "fee": 350000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'March 22–26 2027 (Ilorin), November 1–5 2027 (Ibafo)'
    },
    {
        "num": 52,
        "title": 'Soil Management and Food Production Techniques',
        "category": 'Environmental Sustainability & Management',
        "fee": 300000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'November 15–19 2027 (Ilorin)'
    },
    {
        "num": 53,
        "title": 'International Oil and Gas Development Strategies: Upstream / Downstream Segments',
        "category": 'Oil & Gas Sector',
        "fee": 450000,
        "currency": "NGN",
        "target": 'HR, Admin, Procurement, Senior & Middle Level Management Staff.',
        "schedule": 'August 2–6 2027 (Abuja), October 4–8 2027 (Ibafo)'
    },
    {
        "num": 54,
        "title": 'Local Content Development Strategies in the Oil and Gas Industry',
        "category": 'Oil & Gas Sector',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Top, Senior & Middle Level Management.',
        "schedule": 'June 7–11 2027 (Ilorin), October 4–8 2027 (Abuja)'
    },
    {
        "num": 55,
        "title": 'Building Capacity in Environmental Management: Best Practices in the Oil and Gas Industry',
        "category": 'Oil & Gas Sector',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Top, Senior & Middle Level Management.',
        "schedule": 'May 10–14 2027 (Abuja), July 12–16 2027 (Lagos), September 6–10 2027 (Abuja), November 8–12 2027 (Lagos)'
    },
    {
        "num": 56,
        "title": 'Skill Enhancement for Secretaries and PAs',
        "category": 'Secretarial Administration & Management',
        "fee": 390000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Secretaries.',
        "schedule": 'July 12–16 2027 (Abuja), August 2–6 2027 (Ilorin), October 4–8 2027 (Keffi), November 15–19 2027 (Lagos)'
    },
    {
        "num": 57,
        "title": 'Modern Secretarial Administration Techniques in the Computerization Era',
        "category": 'Secretarial Administration & Management',
        "fee": 390000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Secretaries.',
        "schedule": 'May 30–June 4 2027 (Ilorin), August 16–20 2027 (Abuja), October 11–15 2027 (Keffi)'
    },
    {
        "num": 58,
        "title": 'Executive Secretarial Management: The New Strategies',
        "category": 'Secretarial Administration & Management',
        "fee": 390000,
        "currency": "NGN",
        "target": 'Senior Level Secretaries.',
        "schedule": 'June 7–11 2027 (Ilorin), September 6–10 2027 (Abuja), November 1–5 2027 (Ibafo), November 8–12 2027 (Keffi)'
    },
    {
        "num": 59,
        "title": 'Excel and Power Point Preparation Skill for Secretaries',
        "category": 'Secretarial Administration & Management',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Secretaries and PAs.',
        "schedule": 'May 17–21 2027 (Ilorin), October 4–8 2027 (Ibafo)'
    },
    {
        "num": 60,
        "title": 'Basic Management Workshop For Secretaries and Personal Assistants',
        "category": 'Secretarial Administration & Management',
        "fee": 390000,
        "currency": "NGN",
        "target": 'Secretaries and PAs.',
        "schedule": 'June 7–11 2027 (Abuja), August 23–27 2027 (Ilorin)'
    },
    {
        "num": 61,
        "title": 'Capital Market: Development and Regulations',
        "category": 'Capital Market & Securities Management',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'May 10–14 2027 (Abuja), August 2–6 2027 (Ilorin)'
    },
    {
        "num": 62,
        "title": 'Securities/Stock Market Development and Management',
        "category": 'Capital Market & Securities Management',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'June 7–11 2027 (Abuja), November 8–12 2027 (Ibafo)'
    },
    {
        "num": 63,
        "title": 'Capital Market Management: Foundation of Development and Regulation',
        "category": 'Capital Market & Securities Management',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff, Finance, Audit and Procurement Departments.',
        "schedule": 'August 2–6 2027 (Ilorin), September 6–10 2027 (Abuja), November 15–19 2027 (Ibafo)'
    },
    {
        "num": 64,
        "title": 'Alternative Securities Market: Raising Capital for Businesses (REITS)',
        "category": 'Capital Market & Securities Management',
        "fee": 350000,
        "currency": "NGN",
        "target": 'All Staff.',
        "schedule": 'June 7–11 2027 (Lagos), November 1–5 2027 (Ilorin)'
    },
    {
        "num": 65,
        "title": 'Strategies Against Cybersecurity Vulnerability and Threats',
        "category": 'Information Technology Workshops',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Staff.',
        "schedule": 'July 12–16 2027 (Keffi), August 16–20 2027 (Abuja), October 4–8 2027 (Ibafo), December 6–19 2027 (Lagos)'
    },
    {
        "num": 66,
        "title": 'Microsoft Excel For Managers, Accountants, Statisticians: Intermediate',
        "category": 'Information Technology Workshops',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Senior Level Staff.',
        "schedule": 'June 7–11 2027 (Abuja), November 1–5 2027 (Abuja)'
    },
    {
        "num": 67,
        "title": 'Microsoft Excel For Managers, Accountants, Statisticians: Advanced',
        "category": 'Information Technology Workshops',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Senior Level Staff.',
        "schedule": 'August 2–6 2027 (Ibafo), September 13–17 2027 (Ilorin), November 15–19 2027 (Abuja)'
    },
    {
        "num": 68,
        "title": 'The Role of Public Servants in Legal, Political and Social Development in Nigeria',
        "category": 'Legal & Legislative Studies',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'June 14–18 2027 (Abuja), August 9–13 2027 (Abuja)'
    },
    {
        "num": 69,
        "title": 'Public Service in a Constitutional Democracy: The Prospects and Challenges',
        "category": 'Legal & Legislative Studies',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'March 8–12 2027 (Ilorin), July 19–23 2027 (Abuja)'
    },
    {
        "num": 70,
        "title": 'Fundamentals of Legislative Drafting',
        "category": 'Legal & Legislative Studies',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Legal Department Staff.',
        "schedule": 'October 18–22 2027 (Abuja)'
    },
    {
        "num": 71,
        "title": 'Rule of Law and Good Governance – Impetus for Economic Development',
        "category": 'Legal & Legislative Studies',
        "fee": 390000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'September 13–17 2027 (Ilorin)'
    },
    {
        "num": 72,
        "title": 'Role of Law Makers and Legislative Process in a Democracy',
        "category": 'Legal & Legislative Studies',
        "fee": 390000,
        "currency": "NGN",
        "target": 'Legislators and Related Staff.',
        "schedule": 'April 12–16 2027 (Abuja)'
    },
    {
        "num": 73,
        "title": 'Law Making as a Catalyst for National Development',
        "category": 'Legal & Legislative Studies',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Legislators and Related Staff.',
        "schedule": 'April 19–23 2027 (Abuja)'
    },
    {
        "num": 74,
        "title": 'Legislature as Sustainers of Democracy',
        "category": 'Legal & Legislative Studies',
        "fee": 390000,
        "currency": "NGN",
        "target": 'Legislators and Related Staff.',
        "schedule": 'June 14–18 2027 (Abuja)'
    },
    {
        "num": 75,
        "title": 'Orientation and Induction for Legislators',
        "category": 'Legal & Legislative Studies',
        "fee": 600000,
        "currency": "NGN",
        "target": 'Legislators and Related Staff.',
        "schedule": 'June 21–25 2027 (Abuja)'
    },
    {
        "num": 76,
        "title": 'International Oil and Gas Management Development Strategies: Upstream / Downstream Segments',
        "category": 'Power & Energy Sector',
        "fee": 450000,
        "currency": "NGN",
        "target": 'HR, Admin, Procurement, Senior & Middle Level Management Staff.',
        "schedule": 'April 12–16 2027 (Ibafo), July 12–16 2027 (Abuja)'
    },
    {
        "num": 77,
        "title": 'Building Capacity in Environmental Management: Best Practices in the Oil and Gas Industry',
        "category": 'Power & Energy Sector',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Top, Senior & Middle Level Management.',
        "schedule": 'May 10–14 2027 (Lagos), August 16–20 2027 (Lagos), November 8–12 2027 (Abuja)'
    },
    {
        "num": 78,
        "title": 'Power Sector Reforms and the Impacts on Economic Development of the Nation',
        "category": 'Power & Energy Sector',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'June 14–18 2027 (Abuja), September 6–10 2027 (Ilorin)'
    },
    {
        "num": 79,
        "title": 'Unbundling the Power Sector: Prospects For Economic Growth',
        "category": 'Power & Energy Sector',
        "fee": 390000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'July 12–16 2027 (Abuja)'
    },
    {
        "num": 80,
        "title": 'Tariff and Rate Setting Management For Utilities (Telecoms and Power Sectors): The Impact on Customers',
        "category": 'Power & Energy Sector',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'August 23–27 2027 (Lagos), November 8–12 2027 (Abuja)'
    },
    {
        "num": 81,
        "title": 'Best Practices and Performance Management for Strategic Improvements in the Power Sector (Electricity and Oil & Gas Industry)',
        "category": 'Power & Energy Sector',
        "fee": 390000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'June 7–11 2027 (Abuja), November 15–19 2027 (Ibafo)'
    },
    {
        "num": 82,
        "title": 'Corporate Governance as a Potent Corruption Prevention and Mitigation Strategy in the Energy and Telecom Sectors',
        "category": 'Power & Energy Sector',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'April 12–16 2027 (Ilorin), September 20–24 2027 (Abuja)'
    },
    {
        "num": 83,
        "title": 'Specialised Train-The Trainers Workshop for the Utility Managers in All Sectors of the Economy',
        "category": 'Power & Energy Sector',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'June 14–18 2027 (Abuja), October 11–15 2027 (Ilorin)'
    },
    {
        "num": 84,
        "title": 'Effective Corporate Communication For the Telecom, Oil & Gas, and Power & Energy Sectors',
        "category": 'Power & Energy Sector',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'June 14–18 2027 (Abuja), November 15–19 2027 (Ibafo)'
    },
    {
        "num": 85,
        "title": 'Strategic Planning for the Protection of Marine Environment: Prospects and Challenges',
        "category": 'Maritime & Transportation',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'August 2–6 2027 (Abuja), October 4–8 2027 (Lagos and Ibafo)'
    },
    {
        "num": 86,
        "title": 'Leadership Role for Ports Managers for Improved Productivity',
        "category": 'Maritime & Transportation',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Top, Senior & Middle Level Management.',
        "schedule": 'May 31–June 4 2027 (Ibafo), October 11–15 2027 (Abuja)'
    },
    {
        "num": 87,
        "title": 'Economic Importance of Ports to National Development',
        "category": 'Maritime & Transportation',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Top, Senior & Middle Level Management.',
        "schedule": 'May 17–21 2027 (Ibafo), November 1–5 2027 (Abuja)'
    },
    {
        "num": 88,
        "title": 'Building Capacity in Environmental Management: Best Practices in the Maritime Industry – NPA, NIMASA, Shippers Council, etc.',
        "category": 'Maritime & Transportation',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Top, Senior & Middle Level Management.',
        "schedule": 'June 14–18 2027 (Ibafo), August 9–13 2027 (Abuja), October 11–15 2027 (Lagos and Ibafo)'
    },
    {
        "num": 89,
        "title": 'Managing Infractions at the Seaports For Improved Productivity',
        "category": 'Maritime & Transportation',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Top, Senior & Middle Level Management.',
        "schedule": 'April 5–9 2027 (Lagos), July 12–16 2027 (Ilorin), September 13–17 2027 (Abuja)'
    },
    {
        "num": 90,
        "title": 'Revenue Generation Strategies for Maritime Sector Players',
        "category": 'Maritime & Transportation',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Top, Senior & Middle Level Management.',
        "schedule": 'May 10–14 2027 (Abuja), July 12–16 2027 (Lagos), November 15–19 2027 (Ilorin)'
    },
    {
        "num": 91,
        "title": 'Modern Strategies For Managing Environmental Hazards At The Seaports',
        "category": 'Maritime & Transportation',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Top, Senior & Middle Level Management.',
        "schedule": 'August 9–13 2027 (Lagos)'
    },
    {
        "num": 92,
        "title": 'Strategic Thinking For Ensuring Compliance of Employers of Pensionable Workers for Service Delivery – PENCOM & PFAs, CPFAs',
        "category": 'Pension Management',
        "fee": 390000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'May 10–14 2027 (Ilorin), August 9–13 2027 (Abuja), October 18–22 2027 (Lagos)'
    },
    {
        "num": 93,
        "title": 'Critical Thinking and Problem Solving for Pension Managers and Regulators',
        "category": 'Pension Management',
        "fee": 390000,
        "currency": "NGN",
        "target": 'Top, Senior & Middle Level Management.',
        "schedule": 'June 7–11 2027 (Ilorin), October 4–8 2027 (Abuja)'
    },
    {
        "num": 94,
        "title": 'Effective Communication and Capacity Building For Pension Administrators and Regulators',
        "category": 'Pension Management',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Top, Senior & Middle Level Management.',
        "schedule": 'May 17–21 2027 (Ilorin), September 13–17 2027 (Lagos), November 8–12 2027 (Abuja)'
    },
    {
        "num": 95,
        "title": 'Current Strategies For Pension Administration For Effective Service Delivery',
        "category": 'Pension Management',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff, All Departments.',
        "schedule": 'May 10–14 2027 (Abuja), July 19–23 2027 (Lagos), October 18–22 2027 (Keffi)'
    },
    {
        "num": 96,
        "title": 'Strategies for Effective Business Communication',
        "category": 'Pension Management',
        "fee": 400000,
        "currency": "NGN",
        "target": 'All Staff.',
        "schedule": 'May 10–14 2027 (Ilorin), August 16–20 2027 (Abuja), October 11–15 2027 (Lagos)'
    },
    {
        "num": 97,
        "title": 'Next Generation Challenges & Opportunities for Pension Administrators',
        "category": 'Pension Management',
        "fee": 390000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'July 12–16 2027 (Ilorin), September 13–17 2027 (Abuja), October 18–22 2027 (Lagos)'
    },
    {
        "num": 98,
        "title": 'Regulatory and Operational Strategies for Pension Managers and Executives',
        "category": 'Pension Management',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Middle & Senior Management Staff.',
        "schedule": 'May 10–14 2027 (Ilorin), August 9–13 2027 (Abuja), October 18–22 2027 (Lagos)'
    },
    {
        "num": 99,
        "title": 'Workshop on Office Management and Administrative Skills',
        "category": 'Pension Management',
        "fee": 390000,
        "currency": "NGN",
        "target": 'Middle & Senior Level Staff.',
        "schedule": 'July 12–16 2027 (Abuja), September 6–10 2027 (Ilorin), November 29–December 3 2027 (Lagos)'
    },
    {
        "num": 100,
        "title": 'Communication / Presentations and Public Relations Skills',
        "category": 'Pension Management',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Middle & Senior Level Staff.',
        "schedule": 'May 3–7 2027 (Abuja), August 16–20 2027 (Lagos)'
    },
    {
        "num": 101,
        "title": 'Advanced Public Speaking and Presentation Skills',
        "category": 'Pension Management',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Protocols, EAs and PAs.',
        "schedule": 'July 5–9 2027 (Ilorin), October 11–15 2027 (Lagos)'
    },
    {
        "num": 102,
        "title": 'Enhancing Office Etiquette For Improved Productivity',
        "category": 'Pension Management',
        "fee": 450000,
        "currency": "NGN",
        "target": 'All Staff.',
        "schedule": 'August 9–13 2027 (Ilorin), November 22–26 2027 (Lagos)'
    },
    {
        "num": 103,
        "title": 'Ethical Standards and Organizational Development in the Public Service',
        "category": 'Pension Management',
        "fee": 400000,
        "currency": "NGN",
        "target": 'All Staff.',
        "schedule": 'August 23–27 2027 (Abuja), October 11–15 2027 (Ilorin), November 29–December 3 2027 (Lagos)'
    },
    {
        "num": 104,
        "title": 'Next Generation Digital Strategies and ICT Applications',
        "category": 'Pension Management',
        "fee": 450000,
        "currency": "NGN",
        "target": 'All Staff.',
        "schedule": 'July 5–9 2027 (Ilorin), September 20–24 2027 (Abuja), October 11–15 2027 (Lagos), November 15–19 2027 (Abuja), December 6–10 2027 (Ilorin)'
    },
    {
        "num": 105,
        "title": 'Project Management Essentials: Prospects and Challenges',
        "category": 'Pension Management',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Relevant Staff.',
        "schedule": 'August 23–27 2027 (Abuja), October 11–15 2027 (Ilorin), November 29–December 3 2027 (Lagos)'
    },
    {
        "num": 106,
        "title": 'Monitoring and Impact Evaluation Workshop',
        "category": 'Pension Management',
        "fee": 450000,
        "currency": "NGN",
        "target": 'All Staff.',
        "schedule": 'August 23–27 2027 (Abuja), October 11–15 2027 (Ilorin), November 29–December 3 2027 (Lagos)'
    },
    {
        "num": 107,
        "title": 'Procurement and Vendor Management Skills Workshop',
        "category": 'Pension Management',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Relevant Staff.',
        "schedule": 'June 14–18 2027 (Abuja), September 13–17 2027 (Ilorin)'
    },
    {
        "num": 108,
        "title": 'Resolving Contractual Claims and Disputes',
        "category": 'Pension Management',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Relevant Staff.',
        "schedule": 'June 14–18 2027 (Abuja), September 13–17 2027 (Ilorin)'
    },
    {
        "num": 109,
        "title": 'Basic Data Analytics for Business and Financial Analysts',
        "category": 'Pension Management',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Relevant Staff.',
        "schedule": 'July 26–30 2027 (Abuja), October 18–22 2027 (Lagos), December 6–10 2027 (Abuja)'
    },
    {
        "num": 110,
        "title": 'Software Disaster and Contingency Planning Workshop',
        "category": 'Pension Management',
        "fee": 450000,
        "currency": "NGN",
        "target": 'All Staff.',
        "schedule": 'November 29–December 3 2027 (Keffi), December 6–10 2027 (Lagos and Abuja)'
    },
    {
        "num": 111,
        "title": 'Benefits of Artificial Intelligence to the Civil/Public Service',
        "category": 'Pension Management',
        "fee": 450000,
        "currency": "NGN",
        "target": 'All Staff.',
        "schedule": 'July 26–30 2027 (Abuja), October 18–22 2027 (Lagos), December 6–10 2027 (Abuja)'
    },
    {
        "num": 112,
        "title": 'Ethics and Organizational Productivity',
        "category": 'Pension Management',
        "fee": 450000,
        "currency": "NGN",
        "target": 'All Staff.',
        "schedule": 'July 12–16 2027 (Keffi), August 23–27 2027 (Abuja), October 11–15 2027 (Ilorin), November 29–December 3 2027 (Lagos)'
    },
    {
        "num": 113,
        "title": 'Public Service Rules and Ethical Conduct in Public Sector',
        "category": 'Pension Management',
        "fee": 450000,
        "currency": "NGN",
        "target": 'All Staff.',
        "schedule": 'July 12–16 2027 (Keffi), August 23–27 2027 (Abuja), October 11–15 2027 (Ilorin), November 29–December 3 2027 (Lagos)'
    },
    {
        "num": 114,
        "title": 'Artificial Intelligence Essentials for Beginners: The Basic Tools',
        "category": 'Special Executive Training',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Not specified in the document.',
        "schedule": 'July 26–30 2027 (Abuja), October 18–22 2027 (Lagos), December 6–10 2027 (Abuja)'
    },
    {
        "num": 115,
        "title": 'Pre & Post Service Empowerment Training Programme',
        "category": 'Special Executive Training',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Senior & Middle Level Management Staff.',
        "schedule": 'March 22–April 2 2027 (Ibafo), July 19–30 2027 (Keffi), November 1–12 2027 (Ilorin)'
    },
    {
        "num": 116,
        "title": 'Integrated Auditing and Assurance Workshop',
        "category": 'Special Executive Training',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Relevant Staff.',
        "schedule": 'July 12–16 2027 (Abuja), September 6–10 2027 (Ilorin), November 29–December 3 2027 (Lagos)'
    },
    {
        "num": 117,
        "title": 'Investment Opportunities and Analysis For Retiring Staff',
        "category": 'Special Executive Training',
        "fee": 500000,
        "currency": "NGN",
        "target": 'Relevant Staff.',
        "schedule": 'July 12–16 2027 (Keffi), August 23–27 2027 (Abuja), October 11–15 2027 (Ilorin), November 29–December 3 2027 (Lagos)'
    },
    {
        "num": 118,
        "title": 'Regulatory and Operational Strategies in the Mining Sector',
        "category": 'Special Executive Training',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Relevant Staff.',
        "schedule": 'July 12–16 2027 (Keffi), August 23–27 2027 (Abuja), October 11–15 2027 (Ilorin), November 29–December 3 2027 (Lagos)'
    },
    {
        "num": 119,
        "title": 'Local Content Development Strategies in the Oil and Gas Sector',
        "category": 'Special Executive Training',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Relevant Staff.',
        "schedule": 'July 26–30 2027 (Abuja), October 18–22 2027 (Lagos), December 6–10 2027 (Abuja)'
    },
    {
        "num": 120,
        "title": 'Solid Minerals and Energy Resources for National Economic Development',
        "category": 'Special Executive Training',
        "fee": 450000,
        "currency": "NGN",
        "target": 'Relevant Staff.',
        "schedule": 'July 26–30 2027 (Abuja), October 18–22 2027 (Lagos), December 6–10 2027 (Abuja)'
    },
    {
        "num": 121,
        "title": 'Integrated Auditing and Assurance Workshop',
        "category": 'Special Executive Training',
        "fee": 400000,
        "currency": "NGN",
        "target": 'Relevant Staff.',
        "schedule": 'June 14–18 2027 (Abuja), September 13–17 2027 (Ilorin)'
    },
    {
        "num": 122,
        "title": 'Policy Planning and Implementation Strategies',
        "category": 'Special Executive Training',
        "fee": 400000,
        "currency": "NGN",
        "target": 'All Staff.',
        "schedule": 'June 14–18 2027 (Abuja), September 13–17 2027 (Ilorin)'
    },
    {
        "num": 123,
        "title": 'Preparation for Retirement from Service: The Essential Steps to Take',
        "category": 'Special Executive Training',
        "fee": 450000,
        "currency": "NGN",
        "target": 'All Relevant Staff.',
        "schedule": 'July 12–16 2027 (Keffi), August 23–27 2027 (Abuja), October 11–15 2027 (Ilorin), November 29–December 3 2027 (Lagos)'
    },
    {
        "num": 124,
        "title": 'Investment Opportunities and Analysis For Retiring Staff',
        "category": 'Special Executive Training',
        "fee": 450000,
        "currency": "NGN",
        "target": 'All Relevant Staff.',
        "schedule": 'July 12–16 2027 (Keffi), August 23–27 2027 (Abuja), October 11–15 2027 (Ilorin), November 29–December 3 2027 (Lagos)'
    },
    {
        "num": 125,
        "title": 'Transition from Active Service: The Beneficial Pre-Retirement Lifestyle',
        "category": 'Special Executive Training',
        "fee": 450000,
        "currency": "NGN",
        "target": 'All Relevant Staff.',
        "schedule": 'July 12–16 2027 (Keffi), August 23–27 2027 (Abuja), October 11–15 2027 (Ilorin), November 29–December 3 2027 (Lagos)'
    },
    {
        "num": 126,
        "title": 'Digital Transformation of Public Services: The Era of AI',
        "category": 'Special Executive Training',
        "fee": 450000,
        "currency": "NGN",
        "target": 'All Staff.',
        "schedule": 'July 26–30 2027 (Abuja), October 18–22 2027 (Lagos), December 6–10 2027 (Abuja)'
    },
    {
        "num": 127,
        "title": 'Translating Strategy into Policies That Work',
        "category": 'Special Executive Training',
        "fee": 450000,
        "currency": "NGN",
        "target": 'All Staff.',
        "schedule": 'June 14–18 2027 (Abuja), September 13–17 2027 (Ilorin)'
    },
    {
        "num": 128,
        "title": 'Communication For Public Leaders',
        "category": 'Special Executive Training',
        "fee": 450000,
        "currency": "NGN",
        "target": 'All Staff.',
        "schedule": 'June 14–18 2027 (Abuja), September 13–17 2027 (Ilorin)'
    },
    {
        "num": 129,
        "title": 'Re-Energizing the Public Sector For Improved Productivity',
        "category": 'Special Executive Training',
        "fee": 450000,
        "currency": "NGN",
        "target": 'All Staff.',
        "schedule": 'July 26–30 2027 (Abuja), October 18–22 2027 (Lagos), December 6–10 2027 (Abuja)'
    },
    {
        "num": 130,
        "title": 'Making Policy More Transparent and Effective',
        "category": 'Special Executive Training',
        "fee": 450000,
        "currency": "NGN",
        "target": 'All Staff.',
        "schedule": 'July 26–30 2027 (Abuja), October 18–22 2027 (Lagos), December 6–10 2027 (Abuja)'
    }
]

foreign_raw = [
    # KIGALI - RWANDA (8) - $4,800 USD
    {
        "num": 1,
        "destination": "Kigali",
        "title": "Managing Service Quality and Customer Satisfaction in the Public and Private Sector",
        "category": "Foreign Executive Training",
        "fee": 4800,
        "currency": "USD",
        "target": "Middle/Senior Management Level",
        "schedule": "Aug 2–6, Nov 8–12",
        "duration": "1 Week"
    },
    {
        "num": 2,
        "destination": "Kigali",
        "title": "Capacity Building Workshop on ICT Literacy and Security Awareness",
        "category": "Foreign Executive Training",
        "fee": 4800,
        "currency": "USD",
        "target": "All Staff",
        "schedule": "June 21–25, Oct 11–15",
        "duration": "1 Week"
    },
    {
        "num": 3,
        "destination": "Kigali",
        "title": "Business Process Management Strategies in Public and Private Sectors",
        "category": "Foreign Executive Training",
        "fee": 4800,
        "currency": "USD",
        "target": "Middle/Senior Management Level",
        "schedule": "Sept 6–10",
        "duration": "1 Week"
    },
    {
        "num": 4,
        "destination": "Kigali",
        "title": "Ethical Standards and Organisational Development in the Public Service and the Private Sector",
        "category": "Foreign Executive Training",
        "fee": 4800,
        "currency": "USD",
        "target": "Middle/Senior Management Level",
        "schedule": "Aug 9–13, Nov 29–Dec 3",
        "duration": "1 Week"
    },
    {
        "num": 5,
        "destination": "Kigali",
        "title": "Customer Relationship Management and Retention",
        "category": "Foreign Executive Training",
        "fee": 4800,
        "currency": "USD",
        "target": "All Staff",
        "schedule": "Aug 9–13, Oct 18–22",
        "duration": "1 Week"
    },
    {
        "num": 6,
        "destination": "Kigali",
        "title": "Regulatory Compliance Monitoring and Enforcement in Telecom, Power, Pension and Basic Sectors of the Economy",
        "category": "Foreign Executive Training",
        "fee": 4800,
        "currency": "USD",
        "target": "All Staff",
        "schedule": "Aug 23–27, Oct 18–22, Nov 22–26",
        "duration": "1 Week"
    },
    {
        "num": 7,
        "destination": "Kigali",
        "title": "Next Generation Digital Strategies and ICT Applications for Improved Productivity in the Work Place",
        "category": "Foreign Executive Training",
        "fee": 4800,
        "currency": "USD",
        "target": "All Staff",
        "schedule": "Aug 23–27, Nov 15–19",
        "duration": "1 Week"
    },
    {
        "num": 8,
        "destination": "Kigali",
        "title": "Regulatory and Operational Strategies for Utility Managers and Regulators",
        "category": "Foreign Executive Training",
        "fee": 4800,
        "currency": "USD",
        "target": "All Staff",
        "schedule": "July 19–23, Oct 4–8",
        "duration": "1 Week"
    },

    # DUBAI - UAE (5) - $4,800 USD
    {
        "num": 1,
        "destination": "Dubai",
        "title": "Developing Management Skills For Administrators, SA's, PA's and Secretaries.",
        "category": "Foreign Executive Training",
        "fee": 4800,
        "currency": "USD",
        "target": "Middle/Senior Management Level",
        "schedule": "July 19–23, Nov 15–19",
        "duration": "1 Week"
    },
    {
        "num": 2,
        "destination": "Dubai",
        "title": "Modern Secretarial Administration Techniques in the Computerisation Era",
        "category": "Foreign Executive Training",
        "fee": 4800,
        "currency": "USD",
        "target": "Secretaries, PAs, EAs",
        "schedule": "July 19–23, Nov 15–19",
        "duration": "1 Week"
    },
    {
        "num": 3,
        "destination": "Dubai",
        "title": "Next Generation Challenges & Opportunities for Telecom Other Utility Managers",
        "category": "Foreign Executive Training",
        "fee": 4800,
        "currency": "USD",
        "target": "Relevant Staff",
        "schedule": "Sept 6–10, Oct 11–15",
        "duration": "1 Week"
    },
    {
        "num": 4,
        "destination": "Dubai",
        "title": "Leadership and Management Innovation For Organisational Development Using ICT",
        "category": "Foreign Executive Training",
        "fee": 4800,
        "currency": "USD",
        "target": "Middle/Senior Management Level",
        "schedule": "Aug 23–27, Oct 11–15",
        "duration": "1 Week"
    },
    {
        "num": 5,
        "destination": "Dubai",
        "title": "Interpersonal Skills For Effective Communication and Confidence Building",
        "category": "Foreign Executive Training",
        "fee": 4800,
        "currency": "USD",
        "target": "Middle/Senior Management Level",
        "schedule": "Sept 20–24, Nov 29–Dec 3",
        "duration": "1 Week"
    },

    # LONDON - UK (4) - £4,800 GBP
    {
        "num": 1,
        "destination": "London",
        "title": "Building Capacity For Executives and Top Management Utility Regulators",
        "category": "Foreign Executive Training",
        "fee": 4800,
        "currency": "GBP",
        "target": "Middle/Senior Management Level",
        "schedule": "July 5–9",
        "duration": "1 Week"
    },
    {
        "num": 2,
        "destination": "London",
        "title": "Next Generation Challenges & Opportunities for Telecom Senior Executives",
        "category": "Foreign Executive Training",
        "fee": 4800,
        "currency": "GBP",
        "target": "Middle/Senior Management Level",
        "schedule": "Aug 16–20",
        "duration": "1 Week"
    },
    {
        "num": 3,
        "destination": "London",
        "title": "Capacity Building Workshop on ICT Literacy and Security Awareness",
        "category": "Foreign Executive Training",
        "fee": 4800,
        "currency": "GBP",
        "target": "Middle/Senior Management Level",
        "schedule": "Sept 20–24",
        "duration": "1 Week"
    },
    {
        "num": 4,
        "destination": "London",
        "title": "Infusing Knowledge Management in Public Service and Private Sector",
        "category": "Foreign Executive Training",
        "fee": 4800,
        "currency": "GBP",
        "target": "Middle/Senior Management Level",
        "schedule": "Oct 18–22",
        "duration": "1 Week"
    },

    # HOUSTON, TEXAS - USA (5) - $5,000 - $9,500 USD
    {
        "num": 1,
        "destination": "Houston",
        "title": "Capacity Building Workshop on ICT Literacy, New Innovations and Security Awareness",
        "category": "Foreign Executive Training",
        "fee": 5000,
        "currency": "USD",
        "target": "Middle/Senior Management Level",
        "schedule": "June 21–25",
        "duration": "1 Week"
    },
    {
        "num": 2,
        "destination": "Houston",
        "title": "Strategies for Managing Emerging Concepts of Smart Cities Big Data, AI, EI and 5G: Prospects and Challenges",
        "category": "Foreign Executive Training",
        "fee": 5000,
        "currency": "USD",
        "target": "Middle/Senior Management Level",
        "schedule": "July 19–23",
        "duration": "1 Week"
    },
    {
        "num": 3,
        "destination": "Houston",
        "title": "Infusing Knowledge Management in Public Service and Private Sector For Improved Productivity",
        "category": "Foreign Executive Training",
        "fee": 5000,
        "feeSecondary": 9500,
        "feeNotes": "$5,000 USD (1wk) / $9,500 USD (2wks)",
        "currency": "USD",
        "target": "Middle/Senior Management Level",
        "schedule": "Aug 9–13 (1wk) / Aug 9–20 (2wks)",
        "duration": "1–2 Weeks"
    },
    {
        "num": 4,
        "destination": "Houston",
        "title": "Next Generation Challenges & Opportunities for Telecom & Other Utilities Regulatory Managers",
        "category": "Foreign Executive Training",
        "fee": 5000,
        "feeSecondary": 9500,
        "feeNotes": "$5,000 USD (1wk) / $9,500 USD (2wks)",
        "currency": "USD",
        "target": "Middle/Senior Management Level",
        "schedule": "Oct 11–15 (1wk) / Oct 11–22 (2wks)",
        "duration": "1–2 Weeks"
    },
    {
        "num": 5,
        "destination": "Houston",
        "title": "Capacity Building Workshop on ICT Literacy and Security Awareness",
        "category": "Foreign Executive Training",
        "fee": 5000,
        "feeSecondary": 9500,
        "feeNotes": "$5,000 USD (1wk) / $9,500 USD (2wks)",
        "currency": "USD",
        "target": "Middle/Senior Management Level",
        "schedule": "Nov 8–12 (1wk) / Nov 8–19 (2wks)",
        "duration": "1–2 Weeks"
    }
]

print(f"Local programmes count: {len(local_raw)}")
print(f"Foreign programmes count: {len(foreign_raw)}")
print(f"Total count: {len(local_raw) + len(foreign_raw)}")

kigali_count = len([x for x in foreign_raw if x['destination'] == 'Kigali'])
dubai_count = len([x for x in foreign_raw if x['destination'] == 'Dubai'])
london_count = len([x for x in foreign_raw if x['destination'] == 'London'])
houston_count = len([x for x in foreign_raw if x['destination'] == 'Houston'])

print(f"Kigali: {kigali_count}, Dubai: {dubai_count}, London: {london_count}, Houston: {houston_count}")
