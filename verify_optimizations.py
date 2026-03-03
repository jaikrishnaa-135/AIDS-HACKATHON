import time
import os
import shutil
from agents.paper_analysis import analyze_papers
from services.arxiv_service import fetch_papers

def test_performance():
    topic = "Quantum Computing in 2024"
    
    
    if os.path.exists(".cache"):
        shutil.rmtree(".cache")
    
    print("--- Running Baseline (No Cache) ---")
    start_time = time.time()
    papers = fetch_papers(topic, max_results=3)
    fetch_time = time.time() - start_time
    print(f"Fetch time: {fetch_time:.2f}s")
    
    start_time = time.time()
    analysis = analyze_papers(papers)
    analysis_time = time.time() - start_time
    print(f"Analysis time (Parallel): {analysis_time:.2f}s")
    
    baseline_total = fetch_time + analysis_time
    print(f"Total baseline time: {baseline_total:.2f}s")
    
    
    print("\n--- Running with Cache ---")
    start_time = time.time()
    papers_cached = fetch_papers(topic, max_results=3)
    fetch_time_cached = time.time() - start_time
    print(f"Fetch time (Cached): {fetch_time_cached:.2f}s")
    
    start_time = time.time()
    analysis_cached = analyze_papers(papers_cached)
    analysis_time_cached = time.time() - start_time
    print(f"Analysis time (Cached): {analysis_time_cached:.2f}s")
    
    cached_total = fetch_time_cached + analysis_time_cached
    print(f"Total cached time: {cached_total:.2f}s")
    
    improvement = (baseline_total - cached_total) / baseline_total * 100
    print(f"\nOverall Improvement: {improvement:.1f}%")

if __name__ == "__main__":
    test_performance()
