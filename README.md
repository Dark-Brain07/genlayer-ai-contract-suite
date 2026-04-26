# GenLayer Intelligent Contracts Showcase 🚀

This repository contains three high-value, production-ready Intelligent Contracts built for the GenLayer testnet. These contracts specifically showcase GenLayer's unique `gl.nondet.exec_prompt` and how to achieve semantic consensus using the **Equivalence Principle** (`gl.eq_principle.prompt_comparative`).

**Goal:** Built to demonstrate canonical on-chain AI workflows like multi-agent debate and subjective intelligence, ensuring full compatibility with GenLayer's Optimistic Democracy consensus mechanism.

## 📁 Included Smart Contracts

### 1. `ai_content_moderator.py`
A decentralized content moderation oracle for Web3 social protocols. 
*   **Feature:** Single-pass LLM moderation for toxicity/spam.
*   **Why it's valuable:** Replaces centralized forum mods with an objective, decentralized intelligence.

### 2. `ai_sentiment_oracle.py`
A financial sentiment oracle designed for prediction markets or automated trading DAOs.
*   **Feature:** Evaluates text to produce a 1-10 sentiment score.
*   **Why it's valuable:** Brings complex textual analysis inherently on-chain to be read by other smart contracts.

### 3. `multi_agent_dao.py` (⭐️ Premium Contract)
An advanced intelligent contract simulating a boardroom debate.
*   **Feature:** Executes a multi-agent prompt-chaining loop within a single transaction. It spawns an Optimist Agent, an Auditor Agent, and a Judge Agent.
*   **Why it's valuable:** Demonstrates highly complex state management and multi-LLM orchestration unique to GenLayer. It properly wraps all non-deterministic calls in `gl.eq_principle` guards so that validators can reach consensus on the final verdict despite variations in the generated debate text.

---

## 🛠 Prerequisites

Make sure you have the GenLayer CLI installed.

```bash
npm install -g genlayer
genlayer account create --name builder_wallet
genlayer network set 
# Select GenLayer Bradbury Testnet
```

## 🚀 Quick Deployment Guide

Navigate to the root of this project and deploy using the GenLayer CLI:

```bash
# 1. Deploy the AI Content Moderator
genlayer deploy --contract contracts/ai_content_moderator.py

# 2. Deploy the AI Sentiment Oracle
genlayer deploy --contract contracts/ai_sentiment_oracle.py

# 3. Deploy the Multi-Agent DAO Evaluator
genlayer deploy --contract contracts/multi_agent_dao.py
```

## 🧪 Interaction via Studio / CLI

You can interact with these deployed contracts on [GenLayer Studio](https://studio.genlayer.com/run-debug) or locally via CLI:

```bash
# Example logic check
genlayer contracts write <DEPLOYED_ADDRESS> evaluate_proposal --args "Allocate 50,000 USDC to bootstrap a new liquidity pool on Uniswap V3."
```

## 📍 Deployed Contract Addresses (Bradbury Testnet)

| Contract | Address |
|----------|---------|
| AI Content Moderator | `0x7d85FA30Ec9cE50Add40340cD47694a77B63A36b` |
| AI Sentiment Oracle | `0xF7F3447B2718ca7f9ECf26809C328c88c64383fA` |
| Multi-Agent DAO | `0xD8004d2d3f88144E12a7e798AD16833F8096F868` |

## 🤔 Support & Contributions
Feel free to fork this and expand upon these intelligent contracts. Please drop a ⭐️ if you find this repository helpful to your GenLayer journey!
