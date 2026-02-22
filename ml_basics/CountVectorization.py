from sklearn.feature_extraction.text import CountVectorizer

documents = ["I love Python Python", "Python is a great language", "Machine learning is fascinating", "I love machine learning"]

X = CountVectorizer().fit_transform(documents).toarray()

print(X)