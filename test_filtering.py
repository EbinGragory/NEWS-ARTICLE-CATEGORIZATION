#!/usr/bin/env python3
import json

def test_filtering():
    """Test the filtering functionality with sample data"""
    
    # Sample dataset for testing
    sample_data = [
        {"text": "Football team wins championship", "category": "Sports"},
        {"text": "New tax policy announced", "category": "Politics"},
        {"text": "Stock market reaches new high", "category": "Business"},
        {"text": "AI breakthrough in medical research", "category": "Technology"},
        {"text": "Movie star wins acting award", "category": "Entertainment"},
        {"text": "Basketball playoffs begin", "category": "Sports"},
        {"text": "Election campaign starts", "category": "Politics"}
    ]
    
    # Test filtering by category
    sports_articles = [article for article in sample_data if article["category"] == "Sports"]
    politics_articles = [article for article in sample_data if article["category"] == "Politics"]
    
    print("=== Filtering Test Results ===")
    print(f"Total articles: {len(sample_data)}")
    print(f"Sports articles: {len(sports_articles)}")
    print(f"Politics articles: {len(politics_articles)}")
    
    print("\nSports articles:")
    for article in sports_articles:
        print(f"  - {article['text']}")
        
    print("\nPolitics articles:")
    for article in politics_articles:
        print(f"  - {article['text']}")

if __name__ == "__main__":
    test_filtering()