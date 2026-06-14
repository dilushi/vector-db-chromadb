import chromadb

# 1. Initialze Client & Create a Collection

# Initializa a persistant client to save data 
# in a local directory called "my_chroma_db"

client = chromadb.PersistentClient(path="./my_chroma_db")

# Create a new collection (or grab it if it already exists)
collection = client.get_or_create_collection(name="knowledge_base")

# 2. Add Documents to the Collection

# Add your text data, optional descriptive metadata, and strict unique IDs

collection.add(
    documents=[
        "Python is a versatile programming language used for data science.",
        "The quick brown fox jumps over the lazy dog.",
        "ChromaDB is a local open-source vector database for AI apps.",
        "Enchiladas and tacos are popular dishes in Mexican cuisine."
    ],
    metadatas=[
        {"category": "tech"},
        {"category": "idiom"},
        {"category": "tech"},
        {"category": "food"}
    ],
    ids=["id1", "id2", "id3", "id4"]
)

# 3. Query the Database (Semantic Search)

# Search for documents related to software development
results = collection.query(
    query_texts=["coding and databases"],
    n_results=2 # Limits response to the top 2 closest matches
)

print(results)


# Output
""" {
    'ids': [['id3', 'id1']],
    'distances': [[0.821, 1.145]], # Lower distance means higher similarity
    'metadatas': [[{'category': 'tech'}, {'category': 'tech'}]],
    'documents': [[
        'ChromaDB is a local open-source vector database for AI apps.',
        'Python is a versatile programming language used for data science.'
    ]],
    'uris': None, 'data': None, 'included': ['metadatas', 'documents', 'distances']
}
 """

print("---------------------------")

# Core CRUD Operations
# Manage your vector collection using standard data manipulation routines:
   # • Count entries: Retrieve total records
   
print("Records count: " +  str(collection.count())) # Output: 4
print("---------------------------")

   # • Peek data: Inspect the first few index items 
print(collection.peek())
print("---------------------------")

   # • Filter searches: Add strict constraint parameters using metadata.

print(collection.query(query_texts=["software"], where={"category": "tech"}, n_results=1))
print("---------------------------")

    # • Update records: Overwrite textual data or tag items by matching target IDs.

collection.update(ids=["id1"], documents=["Python is great for AI development."])
print("------Updated---------------------")

    # • Delete records: Clean up old dataset fragments selectively.

    # collection.delete(ids=["id2"])
