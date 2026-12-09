# 패턴 8: 대규모 색인화

documents = [
  {'id': 1,
   'text': '...',
   'source': 'New York Times',
   'created_at': '2025-01-01'
  },
...
]



metadata = []
for j in range(len(docuemnts)):
    meta = {'source': documents['source'][j],
            'created_at': documents['created_at'][j]}
    metadata.append(meta)

    collection.add(
        ids=ids,
        embeddings=vectors,
        metadatas=metadata
    )nnnn



where_conditions = []
for key, value in filters.items():
    where_conditions.append({key: value})

if len(where_conditions) > 1:
    where = {"$and": where_conditions}
elif len(where_conditions) == 1:
    where = where_conditions[0]

results = collection.query(
  query_embeddings=[query_embedding.tolist()],
  where=where
)



results = process_query(model, client, "Top Gaming Laptop", filters={})
print_results(results, df)



results = process_query(model, client,
  "Top Gaming Laptor",
  filters={"created_at": "2025-01-01"})
print_results(results, df)