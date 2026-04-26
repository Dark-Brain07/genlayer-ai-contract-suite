# { "Depends": "py-genlayer:test" }
from genlayer import *

class AIBouncerGame(gl.Contract):
    """
    AI Bouncer Game: Try to convince the AI Bouncer to let you into the exclusive club.
    Demonstrates subjective on-chain intelligence using gl.nondet.exec_prompt.
    """
    total_attempts: u256
    total_admitted: u256

    def __init__(self):
        self.total_attempts = u256(0)
        self.total_admitted = u256(0)

    @gl.public.write
    def try_to_enter(self, player_name: str, excuse: str) -> str:
        self.total_attempts += u256(1)
        
        prompt = (
            "You are a grumpy, hard-to-impress bouncer at the most exclusive club in the universe. "
            f"A person named '{player_name}' walks up to you and says: '{excuse}'. "
            "Decide if you will let them in. Be harsh but fair. "
            "You MUST start your response with exactly either 'ACCESS GRANTED' or 'ACCESS DENIED', followed by a short, witty reason."
        )
        
        def _ask_bouncer() -> str:
            return gl.nondet.exec_prompt(prompt)
            
        result = gl.eq_principle.prompt_comparative(
            _ask_bouncer,
            principle="Both outcomes must yield the exact same decision: either starting with ACCESS GRANTED or ACCESS DENIED."
        )
        
        if result.strip().upper().startswith("ACCESS GRANTED"):
            self.total_admitted += u256(1)
            
        return result
        
    @gl.public.view
    def get_stats(self) -> str:
        return f"Total Attempts: {self.total_attempts} | Admitted VIPs: {self.total_admitted}"
