# Text Analysis Tool

A comprehensive Python application for analyzing text with a user-friendly GUI interface. This tool provides various text analysis features including word counting, sentiment analysis, reading time calculation, and more.

## Features

### Core Text Analysis
- **Word Count**: Count total words in the text
- **Character Count**: Count characters with and without spaces
- **Sentence Count**: Count the number of sentences
- **Paragraph Count**: Count the number of paragraphs
- **Longest Word**: Find the longest word in the text
- **Reading Time**: Calculate estimated reading time
- **Word Frequency**: Analyze most frequently used words

### Sentiment Analysis
- **Overall Sentiment**: Determine if text is positive, negative, or neutral
- **Confidence Score**: Get confidence level of sentiment analysis
- **Detailed Scores**: View breakdown of positive, negative, and neutral scores
- **Context-Aware**: Handles negations and intensifiers
- **Emotion Detection**: Identify specific emotions in the text

### File Operations
- **Load Text Files**: Support for various text file formats
- **Save Analysis**: Export analysis results to text files
- **Smart Encoding**: Automatic encoding detection for text files
- **File Information**: View file statistics and metadata

### User Interface
- **Clean GUI**: Intuitive tkinter-based interface
- **Real-time Analysis**: Instant analysis of entered text
- **Scrollable Areas**: Handle large texts comfortably
- **Status Updates**: Real-time feedback on operations

## Installation

### Prerequisites
- Python 3.7 or higher
- tkinter (usually included with Python)

### Setup
1. Clone or download the project files
2. Ensure all Python files are in the same directory:
   - `main.py` - Main application file
   - `text_processor.py` - Core text processing functions
   - `sentiment_analyzer.py` - Sentiment analysis functionality
   - `file_handler.py` - File input/output operations

3. Run the application:
   ```bash
   python main.py
   ```

### Optional Dependencies
For enhanced functionality, you can install additional libraries:
```bash
pip install -r requirements.txt
```

## Usage

### Starting the Application
Run the main application file:
```bash
python main.py
```

### Basic Text Analysis
1. Enter or paste text into the input area
2. Click "Analyze Text" button
3. View comprehensive analysis results in the results area

### File Operations
1. **Loading Files**: Click "Load File" to import text from a file
2. **Saving Results**: Click "Save Analysis" to export results

### Analysis Results
The tool provides detailed analysis including:
- Basic statistics (words, characters, sentences, paragraphs)
- Reading time estimation
- Longest word identification
- Top 10 most frequent words
- Comprehensive sentiment analysis

## Project Structure

```
text-analysis-tool/
│
├── main.py                 # Main GUI application
├── text_processor.py       # Core text processing functions
├── sentiment_analyzer.py   # Sentiment analysis engine
├── file_handler.py        # File I/O operations
├── requirements.txt       # Optional dependencies
└── README.md             # This documentation
```

### Module Descriptions

#### `main.py`
- Main application entry point
- GUI interface using tkinter
- Coordinates between different modules
- Handles user interactions and display

#### `text_processor.py`
- Core text analysis functions
- Word counting and statistics
- Reading time calculation
- Word frequency analysis
- Text preprocessing utilities

#### `sentiment_analyzer.py`
- Lexicon-based sentiment analysis
- Emotion detection
- Context-aware analysis (negations, intensifiers)
- Sentence-level sentiment analysis

#### `file_handler.py`
- File loading and saving operations
- Multiple encoding support
- File validation and error handling
- Analysis report generation

## Features in Detail

### Text Processing Capabilities
- **Smart Word Counting**: Handles various text formats and punctuation
- **Flexible Character Counting**: Options for with/without spaces
- **Sentence Detection**: Advanced sentence boundary detection
- **Paragraph Analysis**: Intelligent paragraph separation
- **Reading Time**: Customizable words-per-minute calculation

### Sentiment Analysis Engine
- **Lexicon-Based Approach**: Uses curated word lists for accuracy
- **Context Awareness**: Handles negations ("not good" = negative)
- **Intensifier Support**: Recognizes words that strengthen sentiment
- **Confidence Scoring**: Provides reliability estimates
- **Emotion Categories**: Identifies joy, anger, sadness, fear, surprise, disgust

### File Handling Features
- **Multiple Encodings**: UTF-8, UTF-16, Latin-1, CP1252 support
- **Size Limits**: Prevents loading of excessively large files
- **Format Detection**: Automatically detects text vs binary files
- **Safe Filenames**: Generates valid filenames for saved reports

## Customization

### Extending Sentiment Analysis
To add more sentiment words, edit the word lists in `sentiment_analyzer.py`:
```python
self.positive_words.update({'brilliant', 'spectacular', 'phenomenal'})
self.negative_words.update({'dreadful', 'atrocious', 'abysmal'})
```

### Adjusting Reading Speed
Modify the default reading speed in `text_processor.py`:
```python
def __init__(self, default_wpm: int = 250):  # Changed from 200
```

### GUI Customization
Modify the interface in `main.py`:
- Change window size in `self.root.geometry()`
- Adjust colors and fonts in the `setup_ui()` method
- Add new analysis features by extending the results formatting

## Troubleshooting

### Common Issues

1. **ImportError**: Ensure all module files are in the same directory
2. **Encoding Errors**: The tool tries multiple encodings automatically
3. **Large Files**: Files over 10MB are rejected to prevent memory issues
4. **GUI Not Showing**: Ensure tkinter is installed with your Python

### Error Messages
- "No analysis results to save": Perform analysis before saving
- "Please enter some text to analyze": Input area is empty
- "Failed to load file": File doesn't exist or permission denied

## Contributing

This tool is designed to be modular and extensible. To add new features:

1. Create new analysis functions in appropriate modules
2. Add GUI elements in `main.py`
3. Update the results formatting function
4. Test with various text samples

## License

This project is open source and available for educational and personal use.

## Future Enhancements

Potential improvements could include:
- Advanced NLP libraries integration (NLTK, spaCy)
- Machine learning-based sentiment analysis
- Multiple language support
- Text visualization features
- Export to various formats (PDF, CSV, JSON)
- Batch file processing
- Web interface option