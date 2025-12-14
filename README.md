# LogIntel: AI-Powered Log Analysis

A Proof of Concept (POC) that uses **Machine Learning (TF-IDF & Cosine Similarity)** to intelligently group error logs and suggest root causes.

## Problem
Traditional log monitoring tools alert on every occurrence of an error, often leading to "alert fatigue."
## Solution
LogIntel aggregates similar logs into "incidents" based on their semantic similarity, not just exact string matching.

## Tech Stack
- **Python**
- **Scikit-learn** (TF-IDF Vectorization, Cosine Similarity)
- **Pandas** (Data manipulation)

## How It Works
1. **Preprocessing**: Strips timestamps, IPs, and variable numbers to isolate the log pattern.
2. **Vectorization**: TfidfVectorizer converts text to numerical vectors.
3. **Clustering**: Cosine similarity finds logs that are functionally identical.
4. **Insight**: Simple heuristic engine proposes a root cause.

## Usage

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run analysis on the sample file:
   ```bash
   python analyzer.py sample.log
   ```

## Example Output

```text
Found 3 unique event patterns:

Pattern #1 (Count: 3)
Sample: ERROR ConnectionRefusedError: [Errno 111] Connection refused at ...
AI Suggestion: Service is down or firewall blocking port.

Pattern #2 (Count: 2)
Sample: ERROR NullPointerException in module user_auth.py
AI Suggestion: Code bug (missing validation).
```
