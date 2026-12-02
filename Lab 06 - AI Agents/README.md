<h1 align="center">Building Tool-Using AI Agents with Ollama - LAB 06</h1>

<p align="center">
  <strong>PUSL 3205 – Large Language Models and Generative AI</strong>
</p>

<hr>
<h2 align="left">1. Introduction</h2>
This lab is centered on creating AI agents that can engage with external tools, retain data from past conversations, extract information from documents, and interface with external services.
The hands-on tasks utilize Ollama with the llama3.2:3b language model in conjunction with Python libraries and tools. The lab additionally implements workflow automation via Docker and n8n.

<h2 align="left">2. Objectives</h2>
The primary goals of this lab are to:
<ul>
<li>Create an AI agent that executes mathematical tasks utilizing tools.</li>
<li>Enhance the agent by adding multiple new tools.</li>
<li>Develop a memory system that utilizes SQLite to store and access information.</li>
<li>Develop a Retrieval-Augmented Generation (RAG) agent for information retrieval based on documents.</li>
<li>Link an AI agent to Google Calendar for managing and accessing events.</li>
<li>Investigate AI-driven workflow automation with n8n and a locally hosted language model.</li>
</ul>

<h2 align="left">3. Technologies and Tools Used</h2>
The following technologies and tools were used throughout the laboratory:
<ul>
<li>Python</li>
<li>Ollama (llama3.2:3b)</li>
<li>LangChain</li>
<li>LangChain Ollama</li>
<li>SQLite</li>
<li>ChromaDB</li>
<li>Hugging Face Embeddings</li>
<li>Google Calendar API</li>
<li>Google OAuth 2.0</li>
<li>Docker</li>
<li>n8n</li>
<li>Visual Studio Code</li>
</ul>

<h2 align="left">4. Part A – Developing a Calculator Agent</h2>
<h3 align="left">Objectives</h3>
To develop an AI agent capable of utilizing a calculator tool to resolve mathematical issues.
<h3 align="left">Implementation</h3>
The subsequent activities were conducted:
<ul>
<li>Set up the required Python packages.</li>
<li>Created a link with the locally hosted Ollama model.</li>
<li>Created a calculator feature as a tool for agents.</li>
<li>Registered the calculator application with the language model.</li>
<li>Established a loop for executing to handle tool utilization.</li>
<li>Employed PyAutoGUI and Windows Calculator to facilitate graphical calculator functions.</li>
</ul>
<h3 align="left">Additional Exercise – Integrating Multiple Tools</h3>
The agent was enhanced by incorporating extra functionalities, such as:
<ul>
<li>Obtaining the present date and time.</li>
<li>Launching Notepad and typing in text.</li>
<li>Looking for documents according to their titles or file types.</li>
<li>Generating text documents with designated content.</li>
<li>Gathering fundamental data about the computer and its system.</li>
</ul>

<h3 align="left">Results</h3>
The calculator agent underwent testing, which included its interaction with the Windows Calculator app. A comprehensive version that accommodates various tools was also created.

<h2 align="left">5. Part B – Developing an AI Agent with Memory</h2>
<h3 align="left">Objectives</h3>
To enhance an AI agent's capacity to remember information and utilize previously saved details in subsequent discussions.
<h3 align="left">Implementation</h3>
The memory-capable agent was created utilizing SQLite. The execution included:
<ul>
<li>Developing an SQLite database to save data.</li>
<li>Creating a calculator utility.</li>
<li>Creating a memory retrieval feature.</li>
<li>Linking the tools to the Ollama language model.</li>
<li>Allowing the agent to access saved information when answering subsequent inquiries.</li>
</ul>
<h3 align="left">Results</h3>
The agent was evaluated by sharing personal details in one conversation and requesting the same details in a later interaction. It effectively accessed the information that was saved earlier.

<h2 align="left">6. Part C – Developing a RAG-Based AI Agent</h2>
<h3 align="left">Objectives</h3>
To develop an AI agent capable of locating and utilizing pertinent information from a document-centric knowledge base.

<h3 align="left">Implementation</h3>
Three instruments were incorporated into the agent:
<ol>
<li>1.Calculator Utility: Manages mathematical functions and computations.</li>
<li>2.Memory Search Tool: Retrieves data saved from past interactions.</li>
<li>3.RAG Search Tool: Fetches pertinent information from the document repository.</li>
</ol>
The RAG execution encompassed these technologies:
<ul>
<li>PyPDFLoader: Utilized for retrieving information from PDF files.</li>
<li>RecursiveCharacterTextSplitter: Segments extracted text into smaller parts.</li>
<li>Hugging Face Sentence Transformers: Produces embeddings for document material.</li>
<li>ChromaDB: Saves and retrieves the document embeddings</li>
</ul>

<h3 align="left">Results</h3>
The agent was assessed through document-related inquiries, mathematical challenges, and memory recall tasks. Queries that combined several tools were tested as well.

<h2 align="left">7. Part D – Integrating Google Calendar</h2>
<h3 align="left">Objectives</h3>
To enhance the AI agent's capabilities by linking it to Google Calendar.

<h3 align="left">Implementation</h3>
The process of integration encompassed:
<ul>
<li>Activating the Google Calendar API via Google Cloud.</li>
<li>Configuring authentication with Google OAuth 2.0.</li>
<li>Creating a function to access the calendar schedule for the day.</li>
<li>Developing a tool for inserting new calendar events.</li>
<li>Ensuring proper management of date, time, and timezone.</li>
</ul>

<h3 align="left">Results</h3>
The testing of both calendar retrieval and event creation was successful. A test event was included in Google Calendar, and the API reply verified that the event was established.

<h2 align="left">8. Part E – Exploring Workflow Automation with n8n</h2>
<h3 align="left">Objectives</h3>
To gain experience in creating automated workflows using n8n, Docker and a locally hosted language model.

<h3 align="left">Implementation</h3>
The subsequent tasks were conducted or investigated:
<ul>
<li>Set up and arranged Docker Desktop.</li>
<li>Established a Docker volume to preserve n8n information.</li>
<li>Launched n8n using a Docker container.</li>
<li>Opened the n8n interface via the local browser.</li>
<li>Created and implemented a simple automation process.</li>
<li>Linked an AI Agent to the locally operating Ollama model.</li>
<li>Incorporated Basic Memory to preserve dialogue context.</li>
<li>Incorporated Google Calendar features for adding and fetching events.</li>
<li>Investigated the incorporation of a human verification phase prior to generating calendar events.</li>
</ul>

<h3 align="left">Results</h3>
The n8n setup was successfully launched using Docker, and the primary workflow was run. The local Ollama model, memory features, and Google Calendar integration were also evaluated with the AI Agent.
The human approval feature was examined, but the entire approval-driven event creation process was not fully confirmed.

<h2 align="left">9. Overall Learning Outcomes</h2>
Through this laboratory experience, I gained hands-on knowledge and abilities in:
<ul>
<li>Creating AI agents that engage with external tools.</li>
<li>Linking Python applications to locally hosted language models.</li>
<li>Handling dialogue data with SQLite.</li>
<li>Developing RAG applications for retrieving knowledge based on documents.</li>
<li>Engaging with vector databases and text representations.</li>
<li>Linking AI applications to Google Calendar using OAuth authentication.</li>
<li>Developing automated processes with Docker and n8n.</li>
<li>Integrating language models, memory systems, and external services to create more powerful AI applications.</li>

<h2 align="left">10. Possible Future Improvements</h2>
The lab also presents the idea of creating an Intelligent University Assistant. The suggested system might comprise:
<ul>
<li>A dialogue-based interface for obtaining user queries.</li>
<li>RAG-based retrieval of information related to universities.</li>
<li>Integration with Google Calendar to verify availability and generate events post-approval.</li>
<li>Integration of Google Sheets to retrieve and modify student data.</li>
<li>Integration with Google Docs for document creation.</li>
<li>Integration of Gmail for dispatching notifications.</li>
</ul>
These characteristics signify additional advancement possibilities and are not entirely encompassed in the existing implementation.

Other proposed areas for future investigation encompass weather alert systems, tracking GitHub activity, monitoring currency exchange rates, multi-agent university assistants, and automated research oversight.

<h2 align="left">11. Conclusion</h2>
This lab offered a chance to investigate the creation of AI agents equipped with functional tool-using skills. By engaging in various tasks, I acquired skills in calculation tools, conversational memory, document retrieval, Google Calendar integration, and workflow automation.
The study also illustrated how locally hosted language models can integrate with external tools and services to produce more effective and engaging AI applications.


