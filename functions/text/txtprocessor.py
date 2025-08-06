"""
Text Processor Module
====================
Handles core text processing functions including word counting, 
longest word detection, reading time calculation, and frequency analysis.
"""

import re
from collections import Counter
from typing import Dict, List, Tuple, Any


class TextProcessor:
    """Core text processing functionality."""
    
    def __init__(self, default_wpm: int = 200):
        """
        Initialize the TextProcessor.
        
        Args:
            default_wpm: Default words per minute for reading time calculation
        """
        self.default_wpm = default_wpm
        self.word_pattern = re.compile(r'\b\w+\b')
        self.sentence_pattern = re.compile(r'[.!?]+')
        self.paragraph_pattern = re.compile(r'\n\s*\n')
    
    def count_words(self, text: str) -> int:
        """
        Count the number of words in the text.
        
        Args:
            text: Input text to analyze
            
        Returns:
            Number of words in the text
        """
        if not text or not text.strip():
            return 0
        
        words = self.word_pattern.findall(text)
        return len(words)
    
    def count_characters(self, text: str) -> Dict[str, int]:
        """
        Count characters in the text.
        
        Args:
            text: Input text to analyze
            
        Returns:
            Dictionary with character counts with and without spaces
        """
        if not text:
            return {'with_spaces': 0, 'without_spaces': 0}
        
        return {
            'with_spaces': len(text),
            'without_spaces': len(text.replace(' ', '').replace('\t', '').replace('\n', ''))
        }
    
    def count_sentences(self, text: str) -> int:
        """
        Count the number of sentences in the text.
        
        Args:
            text: Input text to analyze
            
        Returns:
            Number of sentences in the text
        """
        if not text or not text.strip():
            return 0
        
        # Clean up the text and find sentence endings
        cleaned_text = text.strip()
        sentences = self.sentence_pattern.split(cleaned_text)
        
        # Filter out empty strings and whitespace-only strings
        sentences = [s.strip() for s in sentences if s.strip()]
        
        return len(sentences)
    
    def count_paragraphs(self, text: str) -> int:
        """
        Count the number of paragraphs in the text.
        
        Args:
            text: Input text to analyze
            
        Returns:
            Number of paragraphs in the text
        """
        if not text or not text.strip():
            return 0
        
        # Split by double newlines and filter empty paragraphs
        paragraphs = self.paragraph_pattern.split(text.strip())
        paragraphs = [p.strip() for p in paragraphs if p.strip()]
        
        return max(len(paragraphs), 1)  # At least 1 paragraph if there's text
    
    def find_longest_word(self, text: str) -> Dict[str, Any]:
        """
        Find the longest word in the text.
        
        Args:
            text: Input text to analyze
            
        Returns:
            Dictionary containing the longest word and its length
        """
        if not text or not text.strip():
            return {'word': '', 'length': 0}
        
        words = self.word_pattern.findall(text.lower())
        
        if not words:
            return {'word': '', 'length': 0}
        
        longest_word = max(words, key=len)
        
        return {
            'word': longest_word,
            'length': len(longest_word)
        }
    
    def calculate_reading_time(self, text: str, wpm: int = None) -> Dict[str, Any]:
        """
        Calculate estimated reading time for the text.
        
        Args:
            text: Input text to analyze
            wpm: Words per minute (uses default if not provided)
            
        Returns:
            Dictionary containing reading time information
        """
        if wpm is None:
            wpm = self.default_wpm
        
        word_count = self.count_words(text)
        
        if word_count == 0:
            return {
                'minutes': 0,
                'seconds': 0,
                'total_seconds': 0,
                'wpm': wpm
            }
        
        total_seconds = (word_count / wpm) * 60
        minutes = int(total_seconds // 60)
        seconds = int(total_seconds % 60)
        
        return {
            'minutes': minutes,
            'seconds': seconds,
            'total_seconds': int(total_seconds),
            'wpm': wpm
        }
    
    def get_word_frequency(self, text: str, top_n: int = 10, 
                          min_length: int = 2) -> List[Tuple[str, int]]:
        """
        Get the most frequent words in the text.
        
        Args:
            text: Input text to analyze
            top_n: Number of top words to return
            min_length: Minimum word length to consider
            
        Returns:
            List of tuples containing (word, frequency) pairs
        """
        if not text or not text.strip():
            return []
        
        # Extract words and convert to lowercase
        words = self.word_pattern.findall(text.lower())
        
        # Filter by minimum length and common stop words
        stop_words = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
            'of', 'with', 'by', 'is', 'are', 'was', 'were', 'be', 'been', 'being',
            'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could',
            'should', 'may', 'might', 'must', 'can', 'this', 'that', 'these',
            'those', 'i', 'you', 'he', 'she', 'it', 'we', 'they', 'me', 'him',
            'her', 'us', 'them', 'my', 'your', 'his', 'her', 'its', 'our', 'their'
        }
        
        filtered_words = [
            word for word in words 
            if len(word) >= min_length and word not in stop_words
        ]
        
        if not filtered_words:
            return []
        
        # Count frequencies and return top N
        word_freq = Counter(filtered_words)
        return word_freq.most_common(top_n)
    
    def get_text_statistics(self, text: str) -> Dict[str, Any]:
        """
        Get comprehensive text statistics.
        
        Args:
            text: Input text to analyze
            
        Returns:
            Dictionary containing various text statistics
        """
        return {
            'word_count': self.count_words(text),
            'character_count': self.count_characters(text),
            'sentence_count': self.count_sentences(text),
            'paragraph_count': self.count_paragraphs(text),
            'longest_word': self.find_longest_word(text),
            'reading_time': self.calculate_reading_time(text),
            'word_frequency': self.get_word_frequency(text)
        }