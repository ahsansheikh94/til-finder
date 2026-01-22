"""Storage layer for TIL entries using JSON files."""

import json
import os
from pathlib import Path
from typing import List, Dict, Optional
from datetime import datetime


class TILStorage:
    """Manages TIL entries stored in a JSON file."""
    
    def __init__(self, config_dir: Optional[str] = None):
        """
        Initialize storage.
        
        Args:
            config_dir: Custom config directory. Defaults to ~/.config/til-finder/
        """
        if config_dir:
            self.config_dir = Path(config_dir)
        else:
            self.config_dir = Path.home() / ".config" / "til-finder"
        
        self.config_dir.mkdir(parents=True, exist_ok=True)
        self.data_file = self.config_dir / "til.json"
        self._ensure_data_file()
    
    def _ensure_data_file(self):
        """Create data file if it doesn't exist."""
        if not self.data_file.exists():
            self._write_data([])
    
    def _read_data(self) -> List[Dict]:
        """Read all TIL entries from storage."""
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    
    def _write_data(self, data: List[Dict]):
        """Write TIL entries to storage."""
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    def add(self, title: str, content: str) -> Dict:
        """
        Add a new TIL entry.
        
        Args:
            title: Title of the TIL entry
            content: Content of the TIL entry
            
        Returns:
            The created entry dictionary
        """
        entries = self._read_data()
        
        entry = {
            "id": len(entries) + 1,
            "title": title,
            "content": content,
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat()
        }
        
        entries.append(entry)
        self._write_data(entries)
        return entry
    
    def get_all(self) -> List[Dict]:
        """Get all TIL entries."""
        return self._read_data()
    
    def search(self, query: str) -> List[Dict]:
        """
        Search TIL entries (basic implementation, fuzzy search handled elsewhere).
        
        Args:
            query: Search query
            
        Returns:
            List of matching entries
        """
        entries = self._read_data()
        query_lower = query.lower()
        
        # Simple text matching for now (fuzzy search is in search.py)
        results = []
        for entry in entries:
            if (query_lower in entry["title"].lower() or 
                query_lower in entry["content"].lower()):
                results.append(entry)
        
        return results
    
    def get_by_id(self, entry_id: int) -> Optional[Dict]:
        """Get a TIL entry by ID."""
        entries = self._read_data()
        for entry in entries:
            if entry["id"] == entry_id:
                return entry
        return None
