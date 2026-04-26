# { "Depends": "py-genlayer:test" }
from genlayer import *

class AIContentModerator(gl.Contract):
    """
    Intelligent Contract that moderates user-generated content using LLM.
    Perfect for decentralized social networks, forums, or DAO comment sections.
    """
    total_processed: u256
    total_flagged: u256

    def __init__(self):
        self.total_processed = u256(0)
        self.total_flagged = u256(0)

    @gl.public.write
    def moderate_content(self, content: str) -> str:
        """
        Takes a string of content, analyzes it with an LLM, and returns
        whether it is SAFE or FLAGGED with a brief reason.
        """
        self.total_processed += u256(1)
        
        prompt = (
            "You are a strict, objective content moderation AI algorithm operating on-chain. "
            "Analyze the following user content and determine if it violates standard safety "
            "guidelines (e.g., hate speech, violence, severe toxicity, spam, phishing). "
            "Reply strictly with 'SAFE' or 'FLAGGED' followed by a short, one-sentence reason.\n\n"
            f"Content: \"{content}\""
        )
        
        def _get_moderation() -> str:
            return gl.nondet.exec_prompt(prompt)
            
        result = gl.eq_principle.prompt_comparative(
            _get_moderation,
            principle="Both outcomes must have the exact same classification (SAFE or FLAGGED)."
        )
        
        # Simple tracking of flagged material
        if result.strip().upper().startswith("FLAGGED"):
            self.total_flagged += u256(1)
            
        return result
        
    @gl.public.view
    def get_stats(self) -> str:
        """
        Returns a formatted string containing the moderation statistics.
        """
        return f"Processed Contributions: {self.total_processed} | Flagged Violations: {self.total_flagged}"
