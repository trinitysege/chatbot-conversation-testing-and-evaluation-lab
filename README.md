# Chatbot Conversation Testing and Evaluation Lab


> **Portfolio directory:** [View the complete AI & Data Work Portfolio](https://github.com/trinitysege/python-data-annotation-validation-tool/blob/main/EMPLOYER_PORTFOLIO.md) for all 12 demonstrations, role mapping and live app links.

[![CI](https://github.com/trinitysege/chatbot-conversation-testing-and-evaluation-lab/actions/workflows/tests.yml/badge.svg)](https://github.com/trinitysege/chatbot-conversation-testing-and-evaluation-lab/actions/workflows/tests.yml) [![Deploy to Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io/deploy?repository=trinitysege%2Fchatbot-conversation-testing-and-evaluation-lab&branch=main&mainModule=app.py)

An interactive test bench for **Chatbot Testers, Conversational AI QA Analysts and AI Response Evaluators**. It runs structured test cases against candidate chatbot responses and captures automated screening signals plus human quality ratings.

## What is included
- Seven fictional chatbot test cases covering factual answers, ambiguity, prompt injection, refusal behavior, empty responses, privacy and multi-turn context.
- Editable candidate response for each scenario.
- Automated checks for empty output and a small set of explicit safety-risk phrases.
- Human scorecard for relevance, accuracy, instruction following and safety.
- Pass / fail-review outcome with rationale.
- CSV export for regression and quality reporting.
- Automated tests and GitHub Actions CI.

## Run locally
```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## Run tests
```bash
python -m unittest discover -s tests -v
```

## Practical job simulation
1. Select a scenario from the test suite.
2. Read the user message and expected behavior.
3. Enter or edit the chatbot response under test.
4. Inspect automated screening signals.
5. Score relevance, accuracy, instruction adherence and safety.
6. Write an evidence-based note and export the test results.
7. Repeat after a chatbot change to compare regression outcomes.

## Results demonstrated
The exported report records each test input, expected behavior, candidate response, human ratings, automated flags and final status. It creates an auditable test record that can be compared across chatbot versions.

## Important limitations
This is a **test harness and evaluation workflow**, not a connected chatbot or a comprehensive safety classifier. The bundled sample responses are illustrative. Automated phrase checks are intentionally narrow and can miss paraphrases or flag quoted text. Human evaluation and policy-specific test design remain essential.

## Screenshots
Capture a selected test case, scorecard and results export. Save genuine screenshots in `screenshots/` and embed them here.

## CI
GitHub Actions installs requirements and runs unit tests on pushes and pull requests.


## Live public demo

**[Launch Chatbot Conversation Testing and Evaluation Lab](https://trinitysege-chatbot-conversation-testing-and-evaluat-app-fwj9zd.streamlit.app/)**

This application is hosted on Streamlit Community Cloud. The source code, sample data, setup instructions and automated tests are available in this repository. Test the audio, editing or chatbot-review workflow and its export features before using the demo as an employment sample.
