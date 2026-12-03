<h1 align="center">University Knowledge Assistant - LAB 05</h1>

<p align="center">
  <strong>PUSL 3205 – Large Language Models and Generative AI</strong>
</p>

<hr>
<h2 align="left">1.Project overview</h2>
This initiative focuses to create a Retrieval-Augmented Generation (RAG) application that allows users to upload PDF documents related to universities and receive answers to questions based on the information in those documents.
The original system employs vector similarity search to extract pertinent content. To improve this method, the project incorporates Hybrid Retrieval and Cross-Encoder Reranking to refine the arrangement of retrieved data and the caliber of generated answers.
The improved architecture merges BM25 keyword search with semantic vector search. Reciprocal Rank Fusion (RRF) combines the two sets of outcomes, and a Cross-Encoder subsequently reorders the retrieved items according to their relevance to the user's inquiry.

<h2 align="left">2.Project objectives</h2>
This project's primary objectives are to:
<ul>
<li>Create a knowledge assistant tailored for universities utilizing Retrieval-Augmented Generation (RAG).</li>
<li>Assist with the upload and handling of several PDF files.</li>
<li>Apply BM25 for information retrieval based on keywords.</li>
<li>Utilize semantic search with vector embeddings to obtain contextually pertinent information.</li>
<li>Integrate keyword-driven and semantic retrieval rankings through Reciprocal Rank Fusion (RRF).</li>
<li>Enhance retrieval precision and result ranking via Cross-Encoder reranking.</li>
<li>Create precise answers that are relevant to the context and based on the information obtained from the document.</li>
<li>Show the names of source documents along with the applicable page numbers to guarantee answer traceability.</li>
<li>Assess the improved RAG system in comparison to the initial Basic RAG version to gauge performance enhancements.</li>
</ul>


<h2 align="left">3. Technologies Used</h2>

<table>
  <thead>
    <tr>
      <th>Technology</th>
      <th>Purpose</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Python</td>
      <td>Main programming language</td>
    </tr>
    <tr>
      <td>LangChain</td>
      <td>Framework for developing the RAG application</td>
    </tr>
    <tr>
      <td>ChromaDB</td>
      <td>Stores and retrieves document embeddings</td>
    </tr>
    <tr>
      <td>Ollama</td>
      <td>Runs language and embedding models locally</td>
    </tr>
    <tr>
      <td>llama3.2:3b</td>
      <td>Generates answers</td>
    </tr>
    <tr>
      <td>qwen3-embedding:0.6b</td>
      <td>Converts text into embeddings</td>
    </tr>
    <tr>
      <td>BM25</td>
      <td>Retrieves content through keyword matching</td>
    </tr>
    <tr>
      <td>Reciprocal Rank Fusion (RRF)</td>
      <td>Combines rankings from both retrieval methods</td>
    </tr>
    <tr>
      <td>Cross-Encoder</td>
      <td>Reorders retrieved content according to relevance</td>
    </tr>
    <tr>
      <td>Streamlit</td>
      <td>Provides the interactive application interface</td>
    </tr>
    <tr>
      <td>PyMuPDF</td>
      <td>Extracts text from PDF documents</td>
    </tr>
    <tr>
      <td>Matplotlib</td>
      <td>Creates evaluation charts</td>
    </tr>
  </tbody>
</table>

### 1. Document Processing Pipeline

```text
University PDF Documents
          |
          v
    PDF Text Extraction
          |
          v
      Text Chunking
          |
          v
   Embedding Generation
          |
          v
       ChromaDB
```

### 2. Question Retrieval and Answer Generation

```text
       User Question
             |
       +-----+-----+
       |           |
       v           v
  BM25 Retrieval  Vector Retrieval
       |           |
       +-----+-----+
             |
             v
  Reciprocal Rank Fusion (RRF)
             |
             v
  Cross-Encoder Reranking
             |
             v
  Relevant Document Chunks
             |
             v
        llama3.2:3b
             |
             v
      Generated Answer
             |
             v
    Answer with References
```
<h2 align="left">5. Implementation</h2>
p>The application integrates multiple components to facilitate intelligent question answering based on uploaded documents.</p>
<p>Its primary features include:</p>
<ul>
  <li>Uploading multiple PDF files through the application interface.</li>
  <li>Extracting text from PDF documents and splitting it into smaller chunks.</li>
  <li>Generating text embeddings and storing them in ChromaDB.</li>
  <li>Retrieving relevant information using BM25 keyword-based search.</li>
  <li>Finding contextually relevant content through semantic vector search.</li>
  <li>Combining retrieval results using Reciprocal Rank Fusion (RRF).</li>
  <li>Reranking retrieved document chunks using a Cross-Encoder.</li>
  <li>Generating context-aware answers based on the retrieved document content.</li>
  <li>Displaying source document filenames and their corresponding page numbers.</li>
  <li>Providing an interactive chat interface using Streamlit.</li>
  <li>Maintaining conversation history within the application.</li>
</ul>

<h2 align="left">6. Project files</h2>

<table>
  <thead>
    <tr>
      <th>File</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>app.py</code></td>
      <td>Runs the Streamlit-based user application.</td>
    </tr>
    <tr>
      <td><code>ingest.py</code></td>
      <td>Handles PDF processing and document indexing.</td>
    </tr>
    <tr>
      <td><code>rag_pipeline.py</code></td>
      <td>Contains the original Basic RAG implementation.</td>
    </tr>
    <tr>
      <td><code>hybrid_retrieval.py</code></td>
      <td>Implements BM25, vector search, Reciprocal Rank Fusion (RRF), and Cross-Encoder reranking.</td>
    </tr>
    <tr>
      <td><code>evaluate.py</code></td>
      <td>Measures and compares retrieval performance.</td>
    </tr>
    <tr>
      <td><code>evaluate_answers.py</code></td>
      <td>Assesses the correctness of generated answers.</td>
    </tr>
    <tr>
      <td><code>comparison_chart.py</code></td>
      <td>Produces evaluation visualisations.</td>
    </tr>
  </tbody>
</table>

<h2 align="left">7. Experimental methodology</h2>
<p>The Basic RAG and Hybrid RAG systems were evaluated using an identical evaluation dataset consisting of eight questions.</p>

<p>Four performance metrics were used for the evaluation:</p>

<ol>
  <li>
    <strong>Recall@5:</strong>
    Assesses whether the relevant source document is found within the top five ranked retrieval results.
  </li>
  <li>
    <strong>Mean Reciprocal Rank (MRR):</strong>
    Evaluates the ranking position of the first relevant source document in the retrieval results.
  </li>
  <li>
    <strong>Response Accuracy:</strong>
    Evaluates the correctness of generated answers using an LLM-as-a-Judge assessment approach.
  </li>
  <li>
    <strong>Retrieval Latency:</strong>
    Measures the time required to complete the retrieval process.
  </li>
</ol>

<h3 align="left">Answer Accuracy Scoring</h3>

<p>To evaluate answer accuracy, each generated response was assigned one of three scores:</p>

<ul>
  <li><strong>1.0</strong> – The response is correct.</li>
  <li><strong>0.5</strong> – The response is partially accurate.</li>
  <li><strong>0.0</strong> – The response is incorrect.</li>
</ul>

<h2 align="left">7. Experimental results</h2>
<h3 align="left">8.1 Retrieval and Answer Quality</h3>

<p>The following table presents the measured performance of both the Basic RAG and Hybrid RAG approaches.</p>
<table>
  <thead>
    <tr>
      <th>Metric</th>
      <th align="right">Basic RAG</th>
      <th align="right">Hybrid RAG</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Recall@5</td>
      <td align="right">0.6250</td>
      <td align="right">0.6250</td>
    </tr>
    <tr>
      <td>MRR</td>
      <td align="right">0.5417</td>
      <td align="right">0.6250</td>
    </tr>
    <tr>
      <td>Answer Correctness</td>
      <td align="right">68.75%</td>
      <td align="right">83.33%</td>
    </tr>
  </tbody>
</table>

<h3 align="left">8.2 Retrieval Latency</h3>
<p>The average retrieval times recorded during testing are presented below.</p>
<table>
  <thead>
    <tr>
      <th>System</th>
      <th align="right">Average Latency</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Basic RAG</td>
      <td align="right">0.4629 seconds</td>
    </tr>
    <tr>
      <td>Hybrid RAG with Reranking</td>
      <td align="right">0.3945 seconds</td>
    </tr>
  </tbody>
</table>

<h2 align="left">9.Evaluation charts</h2>

<p>The following charts provide a visual comparison of the Basic RAG and Hybrid RAG approaches based on the evaluation metrics. They illustrate the differences in retrieval performance, answer correctness, and retrieval latency.</p>
<p align="center">
  <img src="code%20files/rag_comparison_chart.png" alt="Basic RAG vs Hybrid RAG Performance Comparison" width="800">
</p>
<p align="center">
  <img src="code%20files/rag_latency_comparison.png" alt="RAG Latency Comparison" width="800">
</p>

<h2 align="left">10. Discussion of Results</h2>

<p>The evaluation reveals several differences between the performance of the Basic RAG and Hybrid RAG implementations:</p>

<ol>
  <li>
    <strong>Recall@5:</strong>
    Both methods achieved an equal score of 0.6250. Therefore, the Hybrid RAG approach did not demonstrate an improvement in this particular metric.
  </li>
  <li>
    <strong>Mean Reciprocal Rank (MRR):</strong>
    The score increased from 0.5417 to 0.6250, indicating that relevant source documents were ranked higher in the retrieval results.
  </li>
  <li>
    <strong>Answer Accuracy:</strong>
    The result improved from 68.75% to 83.33%, demonstrating better answer quality across the evaluated questions.
  </li>
  <li>
    <strong>Retrieval Latency:</strong>
    The average retrieval time decreased from 0.4629 seconds to 0.3945 seconds, representing an estimated reduction of 14.78%.
  </li>
</ol>
<p>Overall, the findings suggest that integrating keyword-based retrieval, semantic search, Reciprocal Rank Fusion, and Cross-Encoder reranking improved ranking effectiveness and answer accuracy in the evaluation. The Hybrid RAG implementation also recorded lower average retrieval latency compared to the Basic RAG approach.</p>

<h2 align="left">11. Limitations</h2>
<p>Several limitations should be considered when interpreting the evaluation findings:</p>
<ul>
  <li>The evaluation was conducted using a relatively small dataset consisting of only eight questions.</li>
  <li>Recall@5 and MRR were calculated based on source document matching rather than individual relevant text chunks.</li>
  <li>Answer correctness scores were generated using an LLM-as-a-Judge approach, which may introduce evaluation bias.</li>
  <li>System performance may vary depending on the selected documents, user queries, and language models.</li>
  <li>Retrieval latency is influenced by the available hardware resources and local execution environment.</li>
  <li>Uploading and indexing the same PDF multiple times may result in duplicate document chunks.</li>
</ul>

<h2 align="left">12.Conclusion</h2>
This initiative created an improved university knowledge assistant utilizing a RAG framework that combines BM25 keyword searching, semantic vector retrieval, Reciprocal Rank Fusion, and Cross-Encoder reranking.
In comparison to the Basic RAG implementation, the experimental outcomes demonstrated improved MRR and answer accuracy metrics, as well as reduced retrieval latency. Nonetheless, Recall@5 stayed consistent for both methods.
The results show that merging various retrieval methods and implementing reranking enhances the effectiveness of a document-driven university question-answering system.

<h2 align="left">13.Future improvements</h2>

<h2>🚀 10. Future Improvements</h2>

<p>Several improvements could be explored to further enhance the application's performance, reliability, and functionality:</p>

<ul>
  <li>Increase the quantity and diversity of evaluation questions to achieve more reliable performance assessments.</li>
  <li>Evaluate retrieval effectiveness at the individual document chunk level.</li>
  <li>Experiment with different embedding models and Cross-Encoder reranking models.</li>
  <li>Investigate advanced document chunking techniques to improve retrieval relevance.</li>
  <li>Incorporate human evaluation to assess the quality and correctness of generated responses.</li>
  <li>Evaluate the application using a larger and more diverse collection of university documents.</li>
  <li>Implement duplicate detection mechanisms to prevent redundant document indexing.</li>
</ul>
