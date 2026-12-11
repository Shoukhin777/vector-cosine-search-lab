# Vector Cosine Search Lab

Created and owned by Shoukhin.

Rank supplied embedding vectors against a query using bounded exact exhaustive cosine similarity search.

## Usage

Python 3.10+; standard library only. Save this synthetic input as input.json:

```json
{
  "query": [
    1,
    0
  ],
  "documents": [
    {
      "id": "sample-a",
      "vector": [
        1,
        1
      ]
    },
    {
      "id": "sample-b",
      "vector": [
        1,
        0
      ]
    }
  ],
  "k": 2
}
```

```sh
python tool.py input.json
python -m unittest -v
```

Exit 0 means the calculation completed, not that real infrastructure is safe. Invalid input exits 2.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | CLI |
| Runtime | Python 3.10+ |
| Input | Finite numeric query vector, unique document IDs and vectors of matching dimensions, and requested result count. |
| Output | Top-K document IDs and cosine similarity scores, sorted by descending score then ID. |
| Limitations | Exhaustive offline search, not an embedding generator or approximate vector index. Vectors must come from a compatible model and normalization policy. Zero vectors are rejected; floating point scores are approximate. No external services. |

Use synthetic or authorized inputs; review source and examples before integration. No execution permission or external search ranking is implied.

Machine-readable discovery: [project-metadata.json](project-metadata.json), [llms.txt](llms.txt).

## Search topics

#VectorSearch #Embeddings #Rag #CosineSimilarity #InformationRetrieval #Python #UnlimitedbdLabs #Automation #OpenSource #OfflineTools

## License
MIT. See LICENSE.
