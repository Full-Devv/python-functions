"""
Text Analysis Tool - Main Application
====================================
Entry point for the text analysis application with GUI interface.
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, filedialog, messagebox
from pathlib import Path
import sys
import os

# Add the current directory to the path to import our modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from txtprocessor import TextProcessor
from sentimentanalyzer import SentimentAnalyzer
from filehandler import FileHandler


class TextAnalyzerGUI:
    """Main GUI application for text analysis."""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Text Analysis Tool")
        self.root.geometry("800x700")
        self.root.minsize(600, 500)
        
        # Initialize processors
        self.text_processor = TextProcessor()
        self.sentiment_analyzer = SentimentAnalyzer()
        self.file_handler = FileHandler()
        
        self.setup_ui()
        
    def setup_ui(self):
        """Set up the user interface."""
        # Create main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="Text Analysis Tool", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # File operations frame
        file_frame = ttk.LabelFrame(main_frame, text="File Operations", padding="5")
        file_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        file_frame.columnconfigure(1, weight=1)
        
        ttk.Button(file_frame, text="Load File", 
                  command=self.load_file).grid(row=0, column=0, padx=(0, 5))
        ttk.Button(file_frame, text="Save Analysis", 
                  command=self.save_analysis).grid(row=0, column=2, padx=(5, 0))
        
        # Text input area
        input_frame = ttk.LabelFrame(main_frame, text="Text Input", padding="5")
        input_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), 
                        pady=(0, 10))
        input_frame.columnconfigure(0, weight=1)
        input_frame.rowconfigure(0, weight=1)
        
        self.text_input = scrolledtext.ScrolledText(input_frame, height=10, width=50)
        self.text_input.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Analysis button
        ttk.Button(main_frame, text="Analyze Text", command=self.analyze_text,
                  style="Accent.TButton").grid(row=3, column=0, columnspan=3, 
                                             pady=(0, 10))
        
        # Results area
        results_frame = ttk.LabelFrame(main_frame, text="Analysis Results", padding="5")
        results_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S))
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)
        
        self.results_text = scrolledtext.ScrolledText(results_frame, height=12, 
                                                     state=tk.DISABLED)
        self.results_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Status bar
        self.status_var = tk.StringVar(value="Ready")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, 
                              relief=tk.SUNKEN, anchor=tk.W)
        status_bar.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E), 
                       pady=(10, 0))
    
    def load_file(self):
        """Load text from a file."""
        try:
            file_path = filedialog.askopenfilename(
                title="Select Text File",
                filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
            )
            
            if file_path:
                content = self.file_handler.load_text_file(file_path)
                self.text_input.delete(1.0, tk.END)
                self.text_input.insert(1.0, content)
                self.status_var.set(f"Loaded: {Path(file_path).name}")
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load file: {str(e)}")
            self.status_var.set("Error loading file")
    
    def save_analysis(self):
        """Save the analysis results to a file."""
        try:
            results = self.results_text.get(1.0, tk.END).strip()
            if not results:
                messagebox.showwarning("Warning", "No analysis results to save.")
                return
                
            file_path = filedialog.asksavfilename(
                title="Save Analysis Results",
                defaultextension=".txt",
                filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
            )
            
            if file_path:
                self.file_handler.save_text_file(file_path, results)
                self.status_var.set(f"Saved: {Path(file_path).name}")
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save file: {str(e)}")
            self.status_var.set("Error saving file")
    
    def analyze_text(self):
        """Perform comprehensive text analysis."""
        text = self.text_input.get(1.0, tk.END).strip()
        
        if not text:
            messagebox.showwarning("Warning", "Please enter some text to analyze.")
            return
        
        try:
            self.status_var.set("Analyzing...")
            self.root.update()
            
            # Perform all analyses
            word_count = self.text_processor.count_words(text)
            char_count = self.text_processor.count_characters(text)
            sentence_count = self.text_processor.count_sentences(text)
            paragraph_count = self.text_processor.count_paragraphs(text)
            longest_word = self.text_processor.find_longest_word(text)
            reading_time = self.text_processor.calculate_reading_time(text)
            word_freq = self.text_processor.get_word_frequency(text, top_n=10)
            
            sentiment_result = self.sentiment_analyzer.analyze_sentiment(text)
            
            # Format results
            results = self.format_results({
                'word_count': word_count,
                'char_count': char_count,
                'sentence_count': sentence_count,
                'paragraph_count': paragraph_count,
                'longest_word': longest_word,
                'reading_time': reading_time,
                'word_frequency': word_freq,
                'sentiment': sentiment_result
            })
            
            # Display results
            self.results_text.config(state=tk.NORMAL)
            self.results_text.delete(1.0, tk.END)
            self.results_text.insert(1.0, results)
            self.results_text.config(state=tk.DISABLED)
            
            self.status_var.set("Analysis complete")
            
        except Exception as e:
            messagebox.showerror("Error", f"Analysis failed: {str(e)}")
            self.status_var.set("Analysis failed")
    
    def format_results(self, analysis_data):
        """Format analysis results for display."""
        results = []
        results.append("=" * 50)
        results.append("TEXT ANALYSIS RESULTS")
        results.append("=" * 50)
        results.append("")
        
        # Basic statistics
        results.append("BASIC STATISTICS")
        results.append("-" * 20)
        results.append(f"Words: {analysis_data['word_count']:,}")
        results.append(f"Characters (with spaces): {analysis_data['char_count']['with_spaces']:,}")
        results.append(f"Characters (without spaces): {analysis_data['char_count']['without_spaces']:,}")
        results.append(f"Sentences: {analysis_data['sentence_count']:,}")
        results.append(f"Paragraphs: {analysis_data['paragraph_count']:,}")
        results.append("")
        
        # Reading time
        rt = analysis_data['reading_time']
        results.append("READING TIME")
        results.append("-" * 12)
        results.append(f"Estimated reading time: {rt['minutes']} min {rt['seconds']} sec")
        results.append(f"(Based on {rt['wpm']} words per minute)")
        results.append("")
        
        # Longest word
        longest = analysis_data['longest_word']
        results.append("LONGEST WORD")
        results.append("-" * 12)
        results.append(f"Word: '{longest['word']}'")
        results.append(f"Length: {longest['length']} characters")
        results.append("")
        
        # Word frequency
        results.append("TOP 10 MOST FREQUENT WORDS")
        results.append("-" * 28)
        for i, (word, count) in enumerate(analysis_data['word_frequency'], 1):
            results.append(f"{i:2d}. {word:<15} ({count} times)")
        results.append("")
        
        # Sentiment analysis
        sentiment = analysis_data['sentiment']
        results.append("SENTIMENT ANALYSIS")
        results.append("-" * 18)
        results.append(f"Overall sentiment: {sentiment['sentiment'].upper()}")
        results.append(f"Confidence: {sentiment['confidence']:.1%}")
        results.append(f"Positive score: {sentiment['scores']['positive']:.3f}")
        results.append(f"Neutral score: {sentiment['scores']['neutral']:.3f}")
        results.append(f"Negative score: {sentiment['scores']['negative']:.3f}")
        
        return "\n".join(results)


def main():
    """Main function to run the application."""
    root = tk.Tk()
    
    # Set up the style
    style = ttk.Style()
    style.theme_use('clam')
    
    app = TextAnalyzerGUI(root)
    
    # Center the window
    root.update_idletasks()
    x = (root.winfo_screenwidth() - root.winfo_width()) // 2
    y = (root.winfo_screenheight() - root.winfo_height()) // 2
    root.geometry(f"+{x}+{y}")
    
    root.mainloop()


if __name__ == "__main__":
    main()