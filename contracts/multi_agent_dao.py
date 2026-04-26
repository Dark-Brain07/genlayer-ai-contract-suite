# { "Depends": "py-genlayer:test" }
from genlayer import *

class MultiAgentDAO(gl.Contract):
    """
    Advanced Intelligent Contract executing a multi-agent debate.
    Proposals trigger two specialized LLM personas (Optimist & Auditor) 
    to debate the proposal before a final Judge LLM reaches a conclusion.
    """
    total_debates_run: u256
    approved_proposals: u256

    def __init__(self):
        self.total_debates_run = u256(0)
        self.approved_proposals = u256(0)

    @gl.public.write
    def evaluate_proposal(self, proposal_text: str) -> str:
        """
        Takes a new DAO proposal string and runs it through a 3-step
        multi-agent LLM workflow for consensus.
        """
        self.total_debates_run += u256(1)
        
        # Phase 1: The Optimist / Innovator Agent
        opt_prompt = (
            "You are an innovative, risk-tolerant DAO member. Analyze the following proposal, "
            "focusing entirely on the positive potential, opportunities, and benefits. "
            "Keep your argument persuasive and under 50 words.\n\n"
            f"Proposal: {proposal_text}"
        )
        def _get_optimist() -> str:
            return gl.nondet.exec_prompt(opt_prompt)
            
        optimist_view = gl.eq_principle.prompt_comparative(
            _get_optimist,
            principle="Both arguments must convey a substantially similar positive outlook and focus on the same core benefits."
        )
        
        # Phase 2: The Pessimist / Auditor Agent
        pes_prompt = (
            "You are a meticulous, risk-averse DAO security auditor. Analyze the following proposal, "
            "focusing entirely on the negative risks, security flaws, missing details, and potential downsides. "
            "Keep your argument critical and under 50 words.\n\n"
            f"Proposal: {proposal_text}"
        )
        def _get_auditor() -> str:
            return gl.nondet.exec_prompt(pes_prompt)
            
        pessimist_view = gl.eq_principle.prompt_comparative(
            _get_auditor,
            principle="Both arguments must identify the same critical negative risks and flaws."
        )
        
        # Phase 3: The Judge Agent
        judge_prompt = (
            "You are the executive judge of a Decentralized Autonomous Organization. "
            "You have received two conflicting views on a new proposal.\n\n"
            f"Optimist Argument: {optimist_view}\n"
            f"Auditor Argument: {pessimist_view}\n\n"
            "Weigh both sides objectively based on overall net benefit. "
            "Provide a final 1-to-2 sentence verdict. You MUST start your response with either 'APPROVED' or 'REJECTED'."
        )
        def _get_judge() -> str:
            return gl.nondet.exec_prompt(judge_prompt)
            
        final_verdict = gl.eq_principle.prompt_comparative(
            _get_judge,
            principle="Both verdicts must reach the exact same conclusion: either starting with APPROVED or REJECTED."
        )
        
        if final_verdict.strip().upper().startswith("APPROVED"):
            self.approved_proposals += u256(1)
            
        # Return the beautiful transcript of the debate
        transcript = (
            f"Final Verdict: {final_verdict}\n\n"
            f"Optimist View:\n{optimist_view}\n\n"
            f"Auditor View:\n{pessimist_view}"
        )
        return transcript

    @gl.public.view
    def get_protocol_stats(self) -> str:
        return f"Total Debates Evaluated: {self.total_debates_run} | Total Approved: {self.approved_proposals}"
