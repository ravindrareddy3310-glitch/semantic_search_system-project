from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

documents = [
 "AI improves business decisions using data.",
 "Cloud computing stores data on internet.",
 "Exercise keeps body healthy.",
 "Electric vehicles reduce pollution.",
 "Online education provides flexible learning."
]

model = SentenceTransformer('all-MiniLM-L6-v2')
doc_embeddings = model.encode(documents)

def search(query):
    query_embedding = model.encode([query])
    scores = cosine_similarity(query_embedding, doc_embeddings)[0]
    index = scores.argmax()
    return documents[index]