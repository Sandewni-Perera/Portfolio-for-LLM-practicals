# Lab 02: AI in everyday challenges

## Laboratory session

PUSL 3205 – Large Language Models and Generative AI. Group 5 topic: The Busy Student. The project uses Microsoft Copilot as a product-development partner to explore a student time-management problem.

- [Activity outcomes and presentation](activity-outcomes.md)
- [LLM prompts, responses and decisions](llm-process.md)

## Objective

Use an LLM to explore an everyday student challenge and develop a product concept, name, key features, target user and visual mock-up. Explain the development process and AI use in a 2–3 minute presentation.

## Tasks and implementation

### Step 1: Understand the problem

Copilot identified six causes: Poor planning, procrastination, heavy academic workload, digital distractions, multiple responsibilities and weak prioritization skills.

### Step 2: Generate ideas

| Idea | Type | Limitation |
|---|---|---|
| StudySync AI | AI calendar app | Needs updated academic information. |
| FocusBand | Wearable and app | May be uncomfortable. |
| TaskCube | Smart desk organizer | Less useful away from the desk. |
| GroupTrack | Group project app | Needs active participation. |
| CampusLife Hub | App and NFC planner | Many features may overwhelm users. |

Copilot recommended StudySync AI. The next prompt explicitly chose to combine StudySync AI, GroupTrack and CampusLife Hub to cover individual planning, teamwork and personal life without extra hardware.

### Step 3: Combine, name and list features

Copilot suggested UniFlow, CampusSync, StudentSphere, StudyPulse and LifeTrack EDU. CampusSync was selected because it describes synchronizing student responsibilities. Seven initial features were proposed, followed by Notice-to-Action in the visual design.

| Feature | Purpose |
|---|---|
| Smart Academic Planner | Organize lectures, exams and deadlines in one calendar. |
| AI Study Scheduler | Divide large tasks into manageable study sessions. |
| Group Project Hub | Assign tasks, track progress and arrange meetings. |
| Activity & Event Manager | Organize clubs, sports and volunteering. |
| Personal Life Organizer | Manage work shifts, appointments and family commitments. |
| Focus Mode & Productivity Tools | Provide a focus timer and reduce notifications where device permissions allow. |
| AI Priority Assistant | Recommend tasks based on urgency and workload. |
| AI Notice-to-Action | Extract tasks and dates from notices for user review before calendar entry. |

### Step 4: Target user

The proposed primary audience is undergraduates aged 18–25. Nuwan Perera is an illustrative 22-year-old third-year Computer Science student who balances coursework, coding club activities and personal responsibilities.

### Step 5: Risks

| Risk | Proposed solution |
|---|---|
| Data privacy and security | Encryption, secure storage, MFA and sharing controls. |
| Incorrect or outdated schedules | Verify dates and integrate with university systems where supported. |
| Inaccurate AI recommendations | Editable plans and user feedback. |
| Technical reliability | Offline access for key functions, testing and backups. |
| Low adoption | Simple onboarding and useful reminders. |

Privacy and security were prioritized because the proposed system handles personal and academic data.

### Step 6: Additional feature

AI Notice-to-Action converts a university notice into a suggested task and deadline. The user reviews or edits the extracted details before confirming calendar entry. This feature appears in the supplied visual prompts; a separate brainstorming screenshot is not available.

### Step 7: Visual mock-up

Copilot generated a product image and four mobile screens using purple, white and light blue. These are static concept images, not a working application.

### Step 8: Presentation

See the draft [presentation script](activity-outcomes.md#presentation-script).

## Results and evidence

| Required output | Result |
|---|---|
| Product concept | Integrated student productivity app |
| Name | CampusSync |
| Key features | Seven initial features plus Notice-to-Action |
| Target user | Busy university undergraduates |
| Visual mock-up | Product image and four app screens |

![CampusSync product image](screenshots/06-product-image.png)

![CampusSync UI mock-up](screenshots/07-app-screens-mockup.png)

All 29 prompt/response screenshots are linked in [LLM process](llm-process.md).

## Observations

- Comparing limitations made it easier to distinguish the five ideas.
- The combined concept covers more responsibilities than an academic calendar alone, but its scope may make development more complex.
- The persona is hypothetical and has not been validated through interviews.
- The mock-up shows an editable AI extraction result, which is useful because AI can misread notices.
- Navigation labels differ between the product image and four-screen mock-up; these should be standardized in a future design.
- No application, integrations, security controls or AI accuracy tests have been implemented.

## Learning Outcomes

Through this practical activity, I learned how to use a Large Language Model (LLM) as a product development partner.

- I learned how to identify a real-life problem faced by university students.
- I learned how to write clear prompts to get useful responses from AI.
- I understood how to compare different product ideas and combine their best features into one product.
- I learned how to identify target users and create a user persona based on their needs.
- I understood the importance of identifying potential risks and finding suitable solutions.
- I learned how to use AI tools to create product images and mobile application mock-ups.
- I understood that AI-generated responses should be reviewed before making final decisions.

Overall, this activity helped me understand how AI can support creative thinking, problem-solving, and product development. It also helped me improve my prompt-writing skills and understand the importance of human decision-making when using AI tools.

## AI use declaration

Microsoft Copilot was used for idea exploration, product design and image generation. ChatGPT assisted with prompt preparation and drafting/organizing this documentation. Review and personalize the reflection and final documentation before submission. No functional software or empirical results are claimed.
