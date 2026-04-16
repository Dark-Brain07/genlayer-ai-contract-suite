# { "Depends": "py-genlayer:test" }
from genlayer import *

class AISentimentOracle(gl.Contract):
    """
    Intelligent Contract acting as a decentralized Sentiment Oracle.
    Analyzes the sentiment of a given text (news, tweets, price action) 
    and records the latest analysis. Useful for on-chain prediction markets.
    """
    latest_score: u256
    latest_analysis: str
    
    def __init__(self):
        self.latest_score = u256(0)
        self.latest_analysis = "No analysis performed yet."

    @gl.public.write
    def analyze_market_sentiment(self, text: str) -> str:
        """
        Takes Market/News text and returns an expert sentiment analysis.
        Updates state with the latest score and reasoning.
        """
        prompt = (
            "You are an expert crypto financial sentiment analyzer operating as an on-chain oracle. "
            "Analyze the sentiment of the following text on a discrete scale of 1 (extremely negative/bearish) "
            "to 10 (extremely positive/bullish). "
            "You MUST return your response starting exactly with 'SCORE: X' (where X is the integer) "
            "followed by '- ANALYSIS: [Your brief explanation]'.\n\n"
            f"Text: \"{text}\""
        )
        
        response = gl.call_llm(prompt)
        self.latest_analysis = response
        
        # Attempt to parse the score for state storage
        try:
            score_string = response.split("-")[0].replace("SCORE:", "").strip()
            self.latest_score = u256(int(score_string))
        except Exception:
            # Failsafe gracefully if the LLM hallucinated formatting
            pass 

        return response

    @gl.public.view
    def get_latest_sentiment(self) -> str:
        """
        Returns the most recently analyzed sentiment and score.
        """
        return f"Most Recent Score: {self.latest_score}/10 | Details: {self.latest_analysis}"
