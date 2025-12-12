from collections import Counter
def etl_pipeline(strings):
    stopwords = {"the", "a", "is", "and", "in", "on"}
    words = [word.lower() for text in strings for word in text.split()]
    filtered_words = filter(lambda w: w not in stopwords, words)
    return dict(Counter(filtered_words))
texts = ["The cat is on the roof", "A dog is in the yard"]
print(etl_pipeline(texts))
