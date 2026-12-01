import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

documents = [
    "Machine learning é um campo da inteligência artificial que permite que computadores aprendam padrões a partir de dados.",
    "O aprendizado de máquina dá aos sistemas a capacidade de melhorar seu desempenho sem serem explicitamente programados.",
    "Em vez de seguir apenas regras fixas, o machine learning descobre relações escondidas nos dados.",
    "Esse campo combina estatística, algoritmos e poder computacional para extrair conhecimento.",
    "O objetivo é criar modelos capazes de generalizar além dos exemplos vistos no treinamento.",
    "Aplicações de machine learning vão desde recomendações de filmes até diagnósticos médicos.",
    "Os algoritmos de aprendizado de máquina transformam dados brutos em previsões úteis.",
    "Diferente de um software tradicional, o ML adapta-se conforme novos dados chegam.",
    "O aprendizado pode ser supervisionado, não supervisionado ou por reforço, dependendo do tipo de problema.",
    "Na prática, machine learning é o motor que impulsiona muitos avanços em visão computacional e processamento de linguagem natural.",
    "Mais do que encontrar padrões, o machine learning ajuda a tomar decisões baseadas em evidências.",
]


def preprocess(text):
    # transforma para lower
    text_lower = text.lower()

    tokens = nltk.word_tokenize(text_lower)

    # remove palavras não alfnumerios
    return [word for word in tokens if word.isalnum()]

# aqui " ".join é apenas a título de exemplo, para a leitura do print ficar mais simples
# mas na prática " ".join() estaria "revertendo" o word_tokenize, e não faria sentido usar
preprocessed_docs = [" ".join(preprocess(doc)) for doc in documents]    

print(preprocessed_docs)
print('\n\n\n')

# TFIDF
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(preprocessed_docs)

print(tfidf_matrix)

query = "machine learning"

def search_tfidf(query, vectorizer, tfidf_matrix):
    query_vector = vectorizer.transform([query])

    print('\n')
    print(query_vector)
    print('\n\n similaridade de coseno')
    print(cosine_similarity(tfidf_matrix, query_vector).flatten())
    
    similarities = cosine_similarity(tfidf_matrix, query_vector).flatten()

    sorted_by_index_similarities = list(enumerate(similarities))

    print('\n\n\n similaridade sorted')
    print(sorted_by_index_similarities)

    sorted_by_score = sorted(sorted_by_index_similarities, key=lambda p: p[1], reverse=True)

    print('\n\n\n score ranked')

    print(sorted_by_score)
    return sorted_by_score


search_similarities = search_tfidf(query=query, vectorizer=vectorizer, tfidf_matrix=tfidf_matrix)

print('\n\n\n top 10 por score de similaridade \n\n\n')

for index, score in search_similarities[:10]:
    print(f'documento {index}: {documents[index]}') 
