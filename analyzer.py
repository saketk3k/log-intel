import argparse
import re
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def preprocess_log(log_line):
    """
    Cleans log lines by removing timestamps, IP addresses, and numbers 
    to focus on the text pattern.
    """
    # Remove timestamps (YYYY-MM-DD HH:MM:SS)
    log_line = re.sub(r'\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}', '', log_line)
    # Remove IPs
    log_line = re.sub(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', '<IP>', log_line)
    # Remove generic numbers (IDs, ports, etc)
    log_line = re.sub(r'\b\d+\b', '<NUM>', log_line)
    return log_line.strip()

def analyze_logs(file_path, similarity_threshold=0.8):
    print(f"Reading logs from: {file_path}")
    
    with open(file_path, 'r') as f:
        raw_logs = f.readlines()

    # Create a DataFrame
    df = pd.DataFrame(raw_logs, columns=['raw_log'])
    df['cleaned_log'] = df['raw_log'].apply(preprocess_log)
    
    # Vectorize
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = vectorizer.fit_transform(df['cleaned_log'])
    
    print(f"Analyzed {len(df)} log lines.")
    
    # Compute similarity matrix
    cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)
    
    # Grouping logic (Naive clustering for POC)
    visited = [False] * len(df)
    clusters = []

    for i in range(len(df)):
        if visited[i]:
            continue
            
        # Find all logs similar to this one
        similar_indices = np.where(cosine_sim[i] > similarity_threshold)[0]
        
        cluster_logs = []
        for idx in similar_indices:
            if not visited[idx]:
                visited[idx] = True
                cluster_logs.append(df.iloc[idx]['raw_log'].strip())
        
        if cluster_logs:
            clusters.append(cluster_logs)

    # Report
    print(f"\nFound {len(clusters)} unique event patterns:\n")
    print("-" * 60)
    
    for i, cluster in enumerate(clusters):
        print(f"Pattern #{i+1} (Count: {len(cluster)})")
        # Print a representative log
        print(f"Sample: {cluster[0]}")
        
        # Heuristic Root Cause Suggestion based on keywords
        sample_text = cluster[0].lower()
        suggestion = "Unknown - Validate manually"
        if "timeout" in sample_text:
            suggestion = "Network latency or downstream service unresponsive."
        elif "connection refused" in sample_text:
            suggestion = "Service is down or firewall blocking port."
        elif "nullpointer" in sample_text or "keyerror" in sample_text:
            suggestion = "Code bug (missing validation)."
        elif "disk" in sample_text and "full" in sample_text:
            suggestion = "Infrastructure saturation - check volumes."
        
        print(f"AI Suggestion: {suggestion}")
        print("-" * 60)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="LogIntel: AI-powered Log Analysis POC")
    parser.add_argument("logfile", help="Path to the log file")
    args = parser.parse_args()
    
    analyze_logs(args.logfile)
