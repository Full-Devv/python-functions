"""
File Handler Module
==================
Handles file input/output operations for the text analysis tool.
Supports loading and saving text files with proper error handling.
"""

import os
from pathlib import Path
from typing import Optional, Dict, Any
import json
from datetime import datetime


class FileHandler:
    """Handles file operations for text analysis."""
    
    def __init__(self):
        """Initialize the FileHandler."""
        self.supported_encodings = ['utf-8', 'utf-16', 'latin-1', 'cp1252']
        self.max_file_size = 10 * 1024 * 1024  # 10MB limit
    
    def load_text_file(self, file_path: str, encoding: Optional[str] = None) -> str:
        """
        Load text content from a file with automatic encoding detection.
        
        Args:
            file_path: Path to the text file
            encoding: Specific encoding to use (if None, will try multiple encodings)
            
        Returns:
            Text content of the file
            
        Raises:
            FileNotFoundError: If the file doesn't exist
            PermissionError: If the file can't be read
            ValueError: If the file is too large or can't be decoded
        """
        file_path = Path(file_path)
        
        # Check if file exists
        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        # Check file size
        file_size = file_path.stat().st_size
        if file_size > self.max_file_size:
            raise ValueError(f"File too large: {file_size / (1024*1024):.1f}MB. "
                           f"Maximum allowed: {self.max_file_size / (1024*1024):.1f}MB")
        
        # If specific encoding is provided, use it
        if encoding:
            try:
                with open(file_path, 'r', encoding=encoding) as file:
                    return file.read()
            except UnicodeDecodeError:
                raise ValueError(f"Cannot decode file with encoding: {encoding}")
        
        # Try multiple encodings
        last_error = None
        for enc in self.supported_encodings:
            try:
                with open(file_path, 'r', encoding=enc) as file:
                    content = file.read()
                    return content
            except (UnicodeDecodeError, UnicodeError) as e:
                last_error = e
                continue
        
        # If all encodings fail
        raise ValueError(f"Cannot decode file. Tried encodings: {', '.join(self.supported_encodings)}. "
                        f"Last error: {last_error}")
    
    def save_text_file(self, file_path: str, content: str, encoding: str = 'utf-8') -> None:
        """
        Save text content to a file.
        
        Args:
            file_path: Path where to save the file
            content: Text content to save
            encoding: Encoding to use for saving
            
        Raises:
            PermissionError: If the file can't be written
            OSError: If there's an OS-level error
        """
        file_path = Path(file_path)
        
        # Create directory if it doesn't exist
        file_path.parent.mkdir(parents=True, exist_ok=True)
        
        try:
            with open(file_path, 'w', encoding=encoding) as file:
                file.write(content)
        except Exception as e:
            raise OSError(f"Failed to save file: {e}")
    
    def get_file_info(self, file_path: str) -> Dict[str, Any]:
        """
        Get information about a file.
        
        Args:
            file_path: Path to the file
            
        Returns:
            Dictionary containing file information
        """
        file_path = Path(file_path)
        
        if not file_path.exists():
            return {'exists': False}
        
        stat = file_path.stat()
        
        return {
            'exists': True,
            'name': file_path.name,
            'size_bytes': stat.st_size,
            'size_mb': stat.st_size / (1024 * 1024),
            'modified': datetime.fromtimestamp(stat.st_mtime),
            'created': datetime.fromtimestamp(stat.st_ctime),
            'extension': file_path.suffix.lower(),
            'is_text_file': self.is_text_file(file_path)
        }
    
    def is_text_file(self, file_path: str) -> bool:
        """
        Check if a file is likely a text file based on extension and content.
        
        Args:
            file_path: Path to the file
            
        Returns:
            True if the file appears to be a text file
        """
        file_path = Path(file_path)
        
        # Check extension
        text_extensions = {'.txt', '.md', '.rst', '.log', '.csv', '.json', '.xml', '.html', '.htm'}
        if file_path.suffix.lower() in text_extensions:
            return True
        
        # For files without clear extensions, check content
        try:
            # Read first 1024 bytes and check if they're text
            with open(file_path, 'rb') as file:
                chunk = file.read(1024)
                if not chunk:
                    return True  # Empty file
                
                # Check for null bytes (common in binary files)
                if b'\x00' in chunk:
                    return False
                
                # Try to decode as text
                try:
                    chunk.decode('utf-8')
                    return True
                except UnicodeDecodeError:
                    return False
        except Exception:
            return False
    
    def save_analysis_report(self, file_path: str, analysis_data: Dict[str, Any], 
                           original_text: str = "") -> None:
        """
        Save a formatted analysis report.
        
        Args:
            file_path: Path where to save the report
            analysis_data: Analysis results to include
            original_text: Original text that was analyzed (optional)
        """
        report_lines = []
        
        # Header
        report_lines.append("TEXT ANALYSIS REPORT")
        report_lines.append("=" * 50)
        report_lines.append(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report_lines.append("")
        
        # Original text (if provided and not too long)
        if original_text and len(original_text) <= 500:
            report_lines.append("ORIGINAL TEXT")
            report_lines.append("-" * 13)
            report_lines.append(original_text)
            report_lines.append("")
        elif original_text:
            report_lines.append("ORIGINAL TEXT (EXCERPT)")
            report_lines.append("-" * 22)
            report_lines.append(original_text[:500] + "...")
            report_lines.append("")
        
        # Analysis results
        if 'word_count' in analysis_data:
            report_lines.append("BASIC STATISTICS")
            report_lines.append("-" * 16)
            report_lines.append(f"Words: {analysis_data['word_count']:,}")
            
            if 'character_count' in analysis_data:
                char_count = analysis_data['character_count']
                report_lines.append(f"Characters (with spaces): {char_count.get('with_spaces', 0):,}")
                report_lines.append(f"Characters (without spaces): {char_count.get('without_spaces', 0):,}")
            
            if 'sentence_count' in analysis_data:
                report_lines.append(f"Sentences: {analysis_data['sentence_count']:,}")
            
            if 'paragraph_count' in analysis_data:
                report_lines.append(f"Paragraphs: {analysis_data['paragraph_count']:,}")
            
            report_lines.append("")
        
        # Reading time
        if 'reading_time' in analysis_data:
            rt = analysis_data['reading_time']
            report_lines.append("READING TIME")
            report_lines.append("-" * 12)
            report_lines.append(f"Estimated: {rt.get('minutes', 0)} min {rt.get('seconds', 0)} sec")
            report_lines.append(f"(Based on {rt.get('wpm', 200)} words per minute)")
            report_lines.append("")
        
        # Longest word
        if 'longest_word' in analysis_data:
            longest = analysis_data['longest_word']
            report_lines.append("LONGEST WORD")
            report_lines.append("-" * 12)
            report_lines.append(f"Word: '{longest.get('word', 'N/A')}'")
            report_lines.append(f"Length: {longest.get('length', 0)} characters")
            report_lines.append("")
        
        # Word frequency
        if 'word_frequency' in analysis_data:
            report_lines.append("MOST FREQUENT WORDS")
            report_lines.append("-" * 19)
            for i, (word, count) in enumerate(analysis_data['word_frequency'], 1):
                report_lines.append(f"{i:2d}. {word:<15} ({count} times)")
            report_lines.append("")
        
        # Sentiment analysis
        if 'sentiment' in analysis_data:
            sentiment = analysis_data['sentiment']
            report_lines.append("SENTIMENT ANALYSIS")
            report_lines.append("-" * 18)
            report_lines.append(f"Overall sentiment: {sentiment.get('sentiment', 'unknown').upper()}")
            report_lines.append(f"Confidence: {sentiment.get('confidence', 0):.1%}")
            
            scores = sentiment.get('scores', {})
            report_lines.append(f"Positive score: {scores.get('positive', 0):.3f}")
            report_lines.append(f"Neutral score: {scores.get('neutral', 0):.3f}")
            report_lines.append(f"Negative score: {scores.get('negative', 0):.3f}")
            
            # Sentiment words
            if 'sentiment_words' in sentiment and sentiment['sentiment_words']:
                report_lines.append("")
                report_lines.append("Key sentiment words:")
                for word_info in sentiment['sentiment_words'][:5]:
                    report_lines.append(f"  - {word_info['word']} ({word_info['type']})")
        
        # Footer
        report_lines.append("")
        report_lines.append("-" * 50)
        report_lines.append("Generated by Text Analysis Tool")
        
        # Save the report
        report_content = "\n".join(report_lines)
        self.save_text_file(file_path, report_content)
    
    def load_config(self, config_path: str) -> Dict[str, Any]:
        """
        Load configuration from a JSON file.
        
        Args:
            config_path: Path to the configuration file
            
        Returns:
            Configuration dictionary
        """
        try:
            with open(config_path, 'r', encoding='utf-8') as file:
                return json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            return {}
    
    def save_config(self, config_path: str, config: Dict[str, Any]) -> None:
        """
        Save configuration to a JSON file.
        
        Args:
            config_path: Path where to save the configuration
            config: Configuration dictionary to save
        """
        try:
            with open(config_path, 'w', encoding='utf-8') as file:
                json.dump(config, file, indent=2, ensure_ascii=False)
        except Exception as e:
            raise OSError(f"Failed to save configuration: {e}")
    
    def get_safe_filename(self, filename: str) -> str:
        """
        Convert a string to a safe filename by removing invalid characters.
        
        Args:
            filename: Original filename
            
        Returns:
            Safe filename string
        """
        # Remove invalid characters
        invalid_chars = '<>:"/\\|?*'
        safe_name = ''.join(c for c in filename if c not in invalid_chars)
        
        # Replace spaces with underscores
        safe_name = safe_name.replace(' ', '_')
        
        # Limit length
        if len(safe_name) > 100:
            safe_name = safe_name[:100]
        
        # Ensure it's not empty
        if not safe_name:
            safe_name = "untitled"
        
        return safe_name