import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from faq_data import faqs

class FAQChatbot:

    def __init__(self):
        self.questions = [faq["question"] for faq in faqs]
        self.answers = [faq["answer"] for faq in faqs]

        self.vectorizer = TfidfVectorizer()
        self.tfidf_matrix = self.vectorizer.fit_transform(self.questions)

    def preprocess(self, text):
        text = text.lower()
        text = text.translate(str.maketrans('', '', string.punctuation))
        return text

    def get_response(self, user_input):
        user_input = self.preprocess(user_input)

        user_vec = self.vectorizer.transform([user_input])

        similarity = cosine_similarity(user_vec, self.tfidf_matrix)

        index = similarity.argmax()
        score = similarity[0][index]

        if score < 0.2:
            return "Sorry, I don't understand your question."

        return self.answers[index]