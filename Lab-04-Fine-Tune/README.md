<h1 align="center">Fine-Tuning an LLM using LoRA/QLoRA - LAB 04</h1>

<p align="center">
  <strong>PUSL 3205 – Large Language Models and Generative AI</strong>
</p>

<hr>
<h2 align="left">1. Introduction</h2>
This lab activity examined how a pre-trained Large Language Model (LLM) can be tailored using Low-Rank Adaptation (LoRA) and Supervised Fine-Tuning (SFT).
The Qwen2.5-0.5B-Instruct model was chosen as the foundational model to create a University Study Assistant for this project. The goal is to modify the model to deliver valuable insights and suggestions regarding academic tasks, efficient learning strategies, time organization, exam readiness, and study efficiency.

<h2 align="left">2. Objective</h2>
The primary objectives of this practical are to:
<ul>
<li>Acquire hands-on experience in adjusting a current Large Language Model.</li>
<li>Comprehend how LoRA diminishes the computational demands of model fine-tuning.</li>
<li>Create a tailored question-and-answer dataset for training the model.</li>
<li>Apply supervised fine-tuning with the SFTTrainer.</li>
<li>Assess the effectiveness of the modified model utilizing distinct test data.</li>
<li>Examine the distinctions between the initial model and the adjusted version.</li>
</ul>

<h2 align="left">3. Tools and Technologies Used</h2>
The following programming tools and libraries were used throughout the implementation:

<table>
    <thead>
        <tr>
            <th>Tool / Library</th>
            <th>Main Function</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Google Colab</td>
            <td>Cloud-based environment for developing and running the notebook</td>
        </tr>
        <tr>
            <td>Python</td>
            <td>Main programming language</td>
        </tr>
        <tr>
            <td>PyTorch</td>
            <td>Framework for deep learning operations</td>
        </tr>
        <tr>
            <td>Hugging Face Transformers</td>
            <td>Loading and working with the pre-trained language model</td>
        </tr>
        <tr>
            <td>Hugging Face Datasets</td>
            <td>Creating and organising the training and testing datasets</td>
        </tr>
        <tr>
            <td>PEFT</td>
            <td>Implementing parameter-efficient fine-tuning using LoRA</td>
        </tr>
        <tr>
            <td>TRL</td>
            <td>Carrying out supervised fine-tuning</td>
        </tr>
        <tr>
            <td>Accelerate</td>
            <td>Supporting model execution and training</td>
        </tr>
        <tr>
            <td>BitsAndBytes</td>
            <td>Providing quantisation functionality</td>
        </tr>
    </tbody>
</table>

<h2 align="left">4. Selected Pre-trained Language Model</h2>
<p>Model Name: Qwen2.5-0.5B-Instruct</p>

<p>Model Repository: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct</p>
<p> Qwen2.5-0.5B-Instruct was selected as the basis for this endeavor. The current model was loaded prior to initiating the fine-tuning procedure to customize its responses for the university study support area.

<h2 align="left">5. Custom Dataset Development and Preparation</h2>
For this practical, I autonomously generated a unique dataset comprising 30 pairs of questions and answers. The dataset was created specifically for this project rather than being obtained from a pre-existing dataset repository.
The questions and answers were created to focus on typical academic hurdles and study-related tasks encountered by university students.
The primary subjects addressed comprise:
<ul>
  <li>Developing efficient study plans and organizing time.</li>
  <li>Creating methods to combat procrastination.</li>
  <li>Getting ready for tests and evaluations.</li>
  <li>Grasping the concepts of active recall and spaced repetition.</li>
  <li>Enhancing techniques for taking lecture notes.</li>
  <li>Arranging and finishing college tasks.</li>
  <li>Sustaining focus throughout study periods.</li>
  <li>Creating and presenting scholarly talks.</li>
</ul>
  Once the dataset was created, it was transformed into a format appropriate for instruction-based supervised fine-tuning.The 30 samples were separated into training and testing groups with an 80:20 ratio.
  
<table>
    <thead>
        <tr>
            <th>Dataset Category</th>
            <th>Number of Records</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Training data</td>
            <td>24</td>
        </tr>
        <tr>
            <td>Testing data</td>
            <td>6</td>
        </tr>
        <tr>
            <td><strong>Total original dataset</strong></td>
            <td><strong>30</strong></td>
        </tr>
    </tbody>
</table>

  This division enables the model to be assessed with instances that were not part of its training data.


<h2 align="left">6. LoRA Configuration</h2>
Low-Rank Adaptation (LoRA) was utilized to tailor the pre-trained model without modifying all its initial parameters.
The configuration below was used:

<table>
    <thead>
        <tr>
            <th>Configuration Parameter</th>
            <th>Selected Value</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Rank (r)</td>
            <td>8</td>
        </tr>
        <tr>
            <td>LoRA Alpha</td>
            <td>16</td>
        </tr>
        <tr>
            <td>LoRA Dropout</td>
            <td>0.05</td>
        </tr>
        <tr>
            <td>Bias</td>
            <td>None</td>
        </tr>
        <tr>
            <td>Task Type</td>
            <td>CAUSAL_LM</td>
        </tr>
    </tbody>
</table>
The LoRA adapters were fitted to chosen attention and feed-forward projection layers of the model. This method enhances the parameter efficiency of the fine-tuning process.


<h2 align="left">7. Supervised Fine-Tuning and Training Configuration</h2>
The model underwent fine-tuning via the Supervised Fine-Tuning method offered by the TRL library using the SFTTrainer.
The training procedure utilized these configurations:

<table>
    <thead>
        <tr>
            <th>Training Parameter</th>
            <th>Configuration</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Number of epochs</td>
            <td>3</td>
        </tr>
        <tr>
            <td>Training batch size</td>
            <td>2</td>
        </tr>
        <tr>
            <td>Evaluation batch size</td>
            <td>2</td>
        </tr>
        <tr>
            <td>Gradient accumulation steps</td>
            <td>4</td>
        </tr>
        <tr>
            <td>Learning rate</td>
            <td>0.0001</td>
        </tr>
        <tr>
            <td>Maximum sequence length</td>
            <td>512</td>
        </tr>
        <tr>
            <td>Optimisation method</td>
            <td>AdamW</td>
        </tr>
    </tbody>
</table>
The development environment utilized Google Colab, and a Tesla T4 GPU was employed to offer the computational resources for training.
In this phase, the model acquired knowledge from the tailored university study dataset using the established supervised fine-tuning approach.

<h2 align="left">8. Model Evaluation and Performance Comparison</h2>
After the fine-tuning phase, the modified model was assessed using the set-aside testing dataset.
Supplementary study-related inquiries were employed to analyze the produced answers and evaluate the model's effectiveness in tackling various academic subjects.
A comparison was made between the original Qwen2.5-0.5B-Instruct model and the fine-tuned version by posing the same questions to both models.
The evaluation focused on the following aspects:
<ul>
<li>Importance of the produced responses to the inquiries.</li>
<li>Precision and value of the information given.</li>
<li>Uniformity of answers across varied inquiries.</li>
<li>Capability to answer university study-related questions effectively.</li>
</ul>
The real assessment findings and observations will be recorded according to the results achieved during testing.

<h2 align="left">9. Saving and Exporting the Fine-Tuned Model</h2>
Upon finishing the training process, the generated LoRA adapter and tokenizer files were stored for later use.
<ul>
<li>The directory of the exported model includes these files:</li>
<li>adapter_config.json – Contains the settings of the LoRA adapter.</li>
<li>adapter_model.safetensors – Holds the weights of the trained adapter.</li>
<li>tokenizer_config.json – Holds configuration details for the tokenizer.</li>
<li>tokenizer.json – Contains the vocabulary and settings of the tokenizer.</li>
<li>chat_template.jinja – Holds the formatting template for the model's conversations.</li>
</ul>
The adapter directory that was saved has been compressed into a ZIP file called study_assistant_lora_adapter.zip for easier storage and submission.

<h2 align="left">10. GitHub Repository Organisation</h2>
The practical implementation, trained adapter and supporting evidence are organised in the following repository structure:


<h2 align="left">11. Conclusion</h2>
This practical provided me with hands-on experience in modifying an existing Large Language Model by utilizing LoRA and supervised fine-tuning methods.
A unique dataset consisting of 30 question-and-answer pairs was independently created to aid in the development of a University Study Assistant. The process included organizing the dataset, utilizing the pre-trained Qwen model, configuring LoRA, establishing the SFTTrainer, and storing the resulting adapter.
This activity offered hands-on knowledge of parameter-efficient fine-tuning and showed how a pre-trained language model can be tailored to a particular application domain.
The juxtaposition of the original and fine-tuned models allows for an analysis of the effect of domain-specific training on the responses generated by the model.



