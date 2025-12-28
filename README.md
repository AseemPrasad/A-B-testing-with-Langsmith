Prompt A/B Testing System with LangSmith  


This project demonstrates a systematic approach to *prompt engineering* by implementing an A/B testing workflow for multiple prompt strategies. It allows experimentation with LLM outputs, automatic scoring, and result tracking in LangSmith.

*Key Components:*

1. *Prompt Strategies:* Two prompt files (prompt_a.txt and prompt_b.txt) allow testing different ways of phrasing instructions for the LLM.  
2. *Router (router.py)*: Randomly selects a prompt version for each run, simulating traffic routing for A/B testing.  
3. *Model Integration:* Uses a cheap OpenRouter model (mistralai/mistral-7b-instruct) to generate responses efficiently.  
4. *Evaluation (evaluate.py): Automatically scores LLM outputs on **clarity* and *helpfulness* using another LLM.  
5. *LangSmith Logging:* Each run’s input, prompt version, output, and scores are logged for comparison and visualization.

- Practical prompt engineering and experimentation.  
- Integration with LLM APIs (OpenRouter).  
- Automated evaluation using LLMs.  
- Logging and visualization using LangSmith.  
- Multi-run experiment design for meaningful analysis.  
