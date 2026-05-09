from textblob import TextBlob

class SentimentAnalyzer:
    def analyze(self, request: str) -> str:
        """使用TextBlob进行简单情感分析"""
        blob = TextBlob(request)
        polarity = blob.sentiment.polarity

        if polarity > 0.1:
            return "Positive"
        elif polarity < -0.1:
            return "Negative"
        else:
            return "Neutral"