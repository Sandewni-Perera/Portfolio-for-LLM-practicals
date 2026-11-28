<h1 align="center">Developing a Tiny Transformer Language Model - LAB 03</h1>

<p align="center">
  <strong>PUSL 3205 – Large Language Models and Generative AI</strong>
</p>

<hr>
<h2 align="left">1. Introduction</h2>
In this lab, we investigated how to construct and train a small Transformer language model to anticipate the subsequent character in a text series. The practical session enabled us to grasp how the essential elements of a Transformer collaborate, such as token embeddings, positional embeddings, masked self-attention, feed-forward networks, residual connections, and layer normalization.
We utilized the TinyStories dataset and PyTorch to create a character-level language model for the implementation. Once we had the text data ready, we trained the model and tracked its performance by observing training and validation loss. We assessed its performance by analyzing validation loss and perplexity while also testing its capability to produce text from a specified prompt.
Along with constructing the initial model, we tested various architectural configurations to observe how decreasing the Transformer layers and attention heads influenced its performance and text generation.

<h2 align="left">2. Objective</h2>
The primary objective of this practice was to create, train, and assess a compact Transformer language model that anticipates the subsequent character in a sequence. By implementing the project, we acquired hands-on experience with Transformer architecture, text preprocessing, training sequence preparation, model training, evaluation, and text generation.
We additionally evaluated an alternative model configuration to determine if altering the architecture would influence the model's prediction accuracy and the standard of the produced text.

<h2 align="left">3. Tasks and Implementation</h2>
<h3 align="left">Task 1 - Load and explore the dataset</h3>
We started by importing the TinyStories dataset from Hugging Face. We chose a subset of the stories for our implementation and examined the dataset to comprehend the text samples and the range of story lengths.

<h3 align="left">Task 2 - Preprocess the text</h3>
The chosen stories were processed for training through character-level tokenization. We constructed a vocabulary with the distinct characters in the text and established two mappings: stoi for transforming characters into integer IDs and itos for reverting those IDs back to characters.

<h3 align="left">Task 3 - Prepare the input and target sequences</h3>
Upon transforming the text into numerical representation, we set up input and target sequences for predicting the next character. A context window was utilized to segment the encoded text into batches suitable for input into the model during training.

<h3 align="left">Task 4 - Build the transformer architecture</h3>
We developed the Transformer model with PyTorch, including the essential elements needed for next-character prediction. The design featured:
<ul>
<li> Character representations through token embeddings.</li>
 <li>Spatial embeddings to convey details regarding character locations.</li>
 <li>Masked multi-head self-attention enables the understanding of relationships in the input sequence while preventing access to future characters.</li>
 <li>Feedforward networks to handle the information acquired via attention.</li>
 <li>Residual connections to facilitate the flow of information within the network.</li>
 <li>Utilize layer normalization to enhance model stability throughout the training process.</li>
</ul>
These elements were integrated to enable the model to recognize patterns from the previous characters and anticipate the subsequent character in the sequence.

<h3 align="left">Task 5 - Initialize the model</h3>
After finalizing the architecture, we set up the model parameters, loss function, and optimizer. The initial model was set up with an embedding size of 64, four attention heads, two layers of Transformer, and a dropout rate of 0.1.

<h3 align="left">Task 6 - Train the model</h3>
The initial Transformer model underwent training for 500 iterations with the AdamW optimizer. Cross-entropy loss was utilized to assess the prediction error, and backpropagation was carried out to adjust the model's parameters throughout the training process.

<h3 align="left">Task 7 - Monitor training</h3>
Throughout the training process, we documented the training and validation loss at consistent intervals. These values were utilized to generate a loss curve, enabling us to see how the model evolved over time and how its performance on the validation data varied during the training process.

<h3 align="left">Task 8 - Evaluate the model</h3>
Upon completion of training, we evaluate the model utilizing validation loss and perplexity. Perplexity was derived by exponentiating the validation loss, offering an alternative method to evaluate the model's effectiveness in forecasting the subsequent character.

<h3 align="left">Task 9 - Generate stories</h3>
We tested the trained model by employing the prompt "Once upon a time." The model generated extra characters influenced by the patterns it had acquired while training. This enabled us to examine the kind of text the model was capable of generating after training on the TinyStories dataset.

<h3 align="left">Task 10 - Experiment with model settings</h3>
We developed a more compact experimental model to examine the impact of architectural modifications. The number of Transformer layers decreased from two to one, and the number of attention heads was modified from four to two. The embedding dimension and the training iterations were kept identical to those of the initial model.
We evaluated the two models by analyzing their training and validation loss curves, validation loss, perplexity, and the text they generated. This allowed us to see how the changes in architecture influenced both the evaluation outcomes and the text generated by the models.

<h3 align="left">Task 11 - Save the model parameters and configuration</h3>
Ultimately, we preserved the parameters of the initially trained model along with its architecture setup and vocabulary associations. These were saved in a checkpoint file called tiny_transformer_checkpoint.pth. We confirmed that the checkpoint file was successfully created to ensure the trained model could be saved for future utilization.

<h2 align="left">4.Results and evidence</h2>
<h3 align="left">4.1. Original model configuration</h3>
<table>
  <thead>
    <tr>
      <th>Parameter</th>
      <th>Value</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Embedding dimension</td>
      <td>64</td>
    </tr>
    <tr>
      <td>Transformer layers</td>
      <td>2</td>
    </tr>
    <tr>
      <td>Attention heads</td>
      <td>4</td>
    </tr>
    <tr>
      <td>Context length</td>
      <td>64</td>
    </tr>
    <tr>
      <td>Dropout</td>
      <td>0.1</td>
    </tr>
    <tr>
      <td>Training iterations</td>
      <td>500</td>
    </tr>
    <tr>
      <td>Dataset</td>
      <td>TinyStories</td>
    </tr>
  </tbody>
</table>

<h3 align="left">4.2. Original model evaluation</h3>
After completing the training process, the initial model was assessed through validation loss and perplexity.
<table>
  <thead>
    <tr>
      <th>Evaluation Metric</th>
      <th>Result</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Validation Loss</td>
      <td>2.1792</td>
    </tr>
    <tr>
      <td>Perplexity</td>
      <td>8.8392</td>
    </tr>
  </tbody>
</table>
These outcomes were achieved after training the initial model for 500 iterations. The next-character prediction performance on the validation data was evaluated using the validation loss and perplexity.

<h3 align="left">4.3. Experimental model configuration</h3>
For the architecture experiment, we decreased the count of Transformer layers and attention heads while maintaining the embedding dimension and the number of training iterations consistent.
<table>
  <thead>
    <tr>
      <th>Parameter</th>
      <th>Original Model</th>
      <th>Experimental Model</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Embedding dimension</td>
      <td>64</td>
      <td>64</td>
    </tr>
    <tr>
      <td>Transformer layers</td>
      <td>2</td>
      <td>1</td>
    </tr>
    <tr>
      <td>Attention heads</td>
      <td>4</td>
      <td>2</td>
    </tr>
    <tr>
      <td>Training iterations</td>
      <td>500</td>
      <td>500</td>
    </tr>
  </tbody>
</table>
<h3 align="left">4.4. Model performance comparison</h3>
The evaluation results of the original and experimental models are presented below.
<table>
  <thead>
    <tr>
      <th>Parameter</th>
      <th>Original Model</th>
      <th>Experimental Model</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Embedding dimension</td>
      <td>64</td>
      <td>64</td>
    </tr>
    <tr>
      <td>Transformer layers</td>
      <td>2</td>
      <td>1</td>
    </tr>
    <tr>
      <td>Attention heads</td>
      <td>4</td>
      <td>2</td>
    </tr>
    <tr>
      <td>Training iterations</td>
      <td>500</td>
      <td>500</td>
    </tr>
  </tbody>
</table>
The experimental model attained slightly reduced validation loss and perplexity in comparison to the original model. According to the validation batches sampled, this indicates that the experimental model demonstrated a marginally superior performance in next-character prediction with the settings applied in this experiment.
Nonetheless, the gap between the two outcomes was minimal, meaning it cannot be considered proof that a smaller Transformer architecture will consistently outperform others.

<h3 align="left">4.5. Generated text comparison</h3>
The same prompt, "Once upon a time," was used to test both models, which were permitted to generate an extra 300 characters.
The initial model produced text with some identifiable word segments, yet the complete sentences were challenging to comprehend. The experimental model generated mainly nonsensical text; however, certain sections seemed to exhibit longer sentence-like forms and conversational patterns.
Although the experimental output seemed somewhat more organized in some parts, neither model could reliably produce coherent or understandable stories. The comparison indicated that altering the architecture can affect the patterns observed in produced text, but the findings were inadequate to determine that the experimental model was objectively superior.

<h3 align="left">4.6. Evidence</h3>
The outputs and outcomes from the practical will be added to the results folder to assist the implementation.
<ul>
<li>Outputs of dataset examination and preprocessing.</li> 
  <li>Implementation of transformer architecture.</li>
    <li>Outputs from model training.</li>
      <li>Curves for training and validation loss.</li>
        <li>Results for validation loss and perplexity.</li>
          <li>Rephrased generated content.</li>
            <li>Text generated through experimentation.</li>
              <li>Comparison of model architectures.</li>
                <li>Model checkpoint has been saved.</li>
</ul>
<h2 align="left">5. Observations</h2>
During the training phase, the model demonstrated progress in grasping character-level patterns from the TinyStories dataset, evident in the declining training and validation loss.
Nevertheless, during our evaluation of the model through text generation, the results were not always coherent. Both models generated incomplete words, spelling errors, and sentence constructions that were hard to understand. This indicated that while the models had picked up certain patterns from the training data, they remained constrained in their capacity to generate coherent narratives.
The architectural experiment yielded a fascinating outcome. The experimental model, featuring reduced Transformer layers and attention heads, attained marginally lower validation loss and perplexity compared to the original model. Still, the enhancement was minor, and the text produced by both models continued to be restricted in terms of readability and coherence.
The small model size, short training time, and limited dataset subset may have influenced these outcomes. Additional experiments utilizing larger datasets, extended training durations, and varied architectural configurations may enhance the quality of the produced text.

<h2 align="left">6. Learning outcomes</h2>
Completing this practical allowed us to deepen our knowledge of the construction, training, and evaluation of Transformer-based language models. The primary abilities and understanding acquired encompass:
<ul>
<li>Grasping the key elements of a Transformer language model.</li>
<li>Developing a Transformer model utilizing PyTorch.</li>
<li>Executing text preprocessing and tokenization at the character level.</li>
<li>Setting up input and target sequences for predicting the next character.</li>
<li>Comprehending masked multi-head self-attention and positional encodings.</li>
<li>Educating a language model through backpropagation and an optimization algorithm.</li>
<li>Observing training and validation loss throughout the training process.</li>
<li>Assessing a language model through validation loss and perplexity metrics.</li>
<li>Creating text with a trained language model.</li>
<li>Trying out various configurations of Transformer architecture.</li>
<li>Analyzing model assessment outcomes and produced content.</li>
<li>Saving the parameters, configuration, and vocabulary of the trained model for later application.</li>
</ul>
<h2 align="left">7. Repository files</h2>
  The documents associated with this laboratory will be stored in the Lab 03 directory of the practical portfolio.
  <ul>
<li>README.md – Includes the lab summary, goals, execution specifics, findings, insights, and educational takeaways.</li>
<li>notebooks/ – Houses the Jupyter Notebook containing the implementation of the lab assignments.</li>
<li>results/ – Includes screenshots, graphs, generated text examples, and additional supporting materials.</li>
<li>tiny_transformer_checkpoint.pth – Holds the preserved original model parameters, settings, and vocabulary associations.</li>

</ul>
