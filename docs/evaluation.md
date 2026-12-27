# Evaluation starter

Build a representative question set (query, expected facts, source IDs). Evaluate:
- Retrieval recall@k: relevant chunks among retrieved chunks
- Faithfulness: claims supported by retrieved context
- Answer relevance: answer directly addresses question
- Citation accuracy: sources cited actually support answer
- Abstention: unsupported questions should be handled safely

Recommended workflow: log question, retrieved chunks, response, latency, and feedback; review failure cases weekly. Add LangSmith tracing and datasets for repeatable evaluations.
