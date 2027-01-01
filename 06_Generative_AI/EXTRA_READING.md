# Generative AI and LLMs: Extra Reading

Short summaries of topics outside the core curriculum. No notebooks are planned for them.

## Generative AI Fundamentals

- **Introduction to Generative AI**: Models that produce new content.
- **Generative vs Discriminative Models**: Model the data versus the decision boundary.
- **Generative Model Families**: Autoregressive, VAE, GAN and diffusion.

## LLM Fundamentals

- **Pretraining and Scaling**: Next-token training; quality rises with data and compute.
- **Instruction Tuning and RLHF**: Align a base model to follow instructions.

## Tokenization

- **Byte Pair Encoding**: Merge frequent symbol pairs into subwords.
- **WordPiece and SentencePiece**: Two other widely used subword tokenisers.

## Prompt Engineering

- **Zero and Few Shot Prompting**: Instructions alone or with examples.
- **Chain of Thought**: Ask for intermediate reasoning steps.
- **Prompt Evaluation and Iteration**: Change prompts against a fixed test set.

## Embeddings

- **Sentence and Document Embeddings**: One vector for a whole text.
- **Similarity Metrics**: Cosine, dot product and Euclidean distance.
- **Embedding Model Comparison**: Choose by retrieval quality on your data, size and cost.

## Vector Databases

- **Vector Database Fundamentals**: Store vectors and search by similarity.
- **FAISS Chroma and Pgvector**: A search library, an embedded store and a Postgres extension.

## RAG

- **RAG Fundamentals**: Retrieve documents, then generate from them.
- **Retrieval Strategies**: Dense, sparse and combined search.

## Advanced RAG

- **Query Transformation**: Rewrite or split a question before retrieval.
- **GraphRAG**: Retrieve over a graph of entities and relations.

## Fine Tuning

- **Dataset Preparation**: Clean, deduplicated, representative examples.
- **Supervised Fine Tuning**: Train on input and target pairs.
- **Preference Optimization DPO**: Learn from preferred and rejected answers.

## PEFT LoRA QLoRA

- **PEFT Overview**: Train a small number of extra parameters.
- **QLoRA**: LoRA on a 4-bit quantised base model.
- **PEFT Method Comparison**: LoRA is the usual start; QLoRA when memory is tight.

## LLM Evaluation

- **Text Generation Metrics**: BLEU, ROUGE and similarity scores, with limits.
- **Benchmarks**: Standard test sets that may not match your task.
- **LLM as a Judge**: Model grading, to be checked against human labels.

## LLM Security

- **LLM Threat Model**: Assets, attackers and entry points.
- **Jailbreaks and Guardrails**: Attempts to bypass rules, and layered defences.
- **Data Privacy and Leakage**: Keep sensitive data out of prompts, training and logs.

## Multimodal AI

- **Multimodal Fundamentals**: Combine text, images and audio.
- **CLIP**: A shared embedding space for images and text.
- **Vision Language Models**: Answer questions about images.
- **Speech and Audio Models**: Transcription and speech synthesis.

## Local LLMs

- **Local LLM Fundamentals**: Run open-weight models on your own hardware.
- **Ollama and Llama Cpp**: Simple local runtimes for quantised models.
- **Hugging Face Transformers**: Library for loading and using open models.
- **Hardware Sizing**: Memory depends on weights, precision and context.

## Model Quantization

- **Quantization Fundamentals**: Lower precision to save memory.
- **Post Training Quantization**: Quantise an already trained model.
- **GPTQ AWQ and GGUF**: Two quantisation methods and one file format.

## Inference Optimization

- **Inference Fundamentals**: Prefill the prompt, then decode token by token.
- **KV Cache and Batching**: Reuse attention state and share the hardware.
- **Speculative Decoding**: A small model drafts and the large one verifies.
- **VLLM and Serving Engines**: High-throughput model servers.
- **Latency and Throughput Benchmarking**: Measure time to first token and tokens per second.

[Back to Generative AI and LLMs](README.md)
