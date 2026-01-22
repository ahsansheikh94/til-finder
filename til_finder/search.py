"""Fuzzy search functionality for TIL entries."""

from typing import List, Dict
from thefuzz import fuzz, process


class FuzzySearcher:
    """Provides fuzzy search capabilities for TIL entries."""
    
    def __init__(self, entries: List[Dict]):
        """
        Initialize searcher with entries.
        
        Args:
            entries: List of TIL entry dictionaries
        """
        self.entries = entries
        # Create searchable strings combining title and content
        self.searchable_strings = [
            f"{entry['title']} {entry['content']}" for entry in entries
        ]
    
    def search(self, query: str, limit: int = 10, min_score: int = 50) -> List[Dict]:
        """
        Perform fuzzy search on entries using multiple scoring methods.
        
        Args:
            query: Search query
            limit: Maximum number of results to return
            min_score: Minimum similarity score (0-100)
            
        Returns:
            List of matching entries sorted by relevance
        """
        if not self.entries:
            return []
        
        query_lower = query.lower()
        scored_entries = []
        
        # Score each entry using multiple methods
        for idx, entry in enumerate(self.entries):
            title = entry['title']
            content = entry['content']
            title_lower = title.lower()
            content_lower = content.lower()
            
            # Calculate multiple scores
            title_ratio = fuzz.ratio(query_lower, title_lower)
            title_partial = fuzz.partial_ratio(query_lower, title_lower)
            title_token_sort = fuzz.token_sort_ratio(query_lower, title_lower)
            title_token_set = fuzz.token_set_ratio(query_lower, title_lower)
            
            content_ratio = fuzz.ratio(query_lower, content_lower)
            content_partial = fuzz.partial_ratio(query_lower, content_lower)
            content_token_sort = fuzz.token_sort_ratio(query_lower, content_lower)
            
            # Combined score (weight title more heavily)
            combined_score = max(
                title_ratio,
                title_partial,
                title_token_sort,
                title_token_set,
                content_ratio * 0.7,  # Content matches weighted less
                content_partial * 0.7,
                content_token_sort * 0.7
            )
            
            # Bonus for exact substring matches
            if query_lower in title_lower:
                combined_score = max(combined_score, 90)
            if query_lower in content_lower:
                combined_score = max(combined_score, 80)
            
            if combined_score >= min_score:
                entry_copy = entry.copy()
                entry_copy["_score"] = int(combined_score)
                scored_entries.append((combined_score, entry_copy))
        
        # Sort by score (highest first) and return top results
        scored_entries.sort(key=lambda x: x[0], reverse=True)
        results = [entry for _, entry in scored_entries[:limit]]
        
        return results
    
    def find_best_match(self, query: str, min_score: int = 50) -> Dict:
        """
        Find the best matching entry.
        
        Args:
            query: Search query
            min_score: Minimum similarity score
            
        Returns:
            Best matching entry or None if no match found
        """
        results = self.search(query, limit=1, min_score=min_score)
        return results[0] if results else None
