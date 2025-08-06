"""
Sentiment Analyzer Module
========================
Handles sentiment analysis using a lexicon-based approach.
Analyzes text to determine positive, negative, or neutral sentiment.
"""

import re
from typing import Dict, List, Any
from collections import defaultdict


class SentimentAnalyzer:
    """Sentiment analysis functionality using lexicon-based approach."""
    
    def __init__(self):
        """Initialize the SentimentAnalyzer with predefined word lists."""
        self.positive_words = {
            'excellent', 'amazing', 'wonderful', 'fantastic', 'great', 'good', 
            'awesome', 'brilliant', 'outstanding', 'perfect', 'superb', 'marvelous',
            'love', 'like', 'enjoy', 'happy', 'pleased', 'satisfied', 'delighted',
            'thrilled', 'excited', 'passionate', 'beautiful', 'attractive', 'stunning',
            'incredible', 'remarkable', 'impressive', 'successful', 'triumph', 'victory',
            'win', 'achieve', 'accomplish', 'succeed', 'progress', 'improve', 'better',
            'best', 'positive', 'optimistic', 'confident', 'proud', 'grateful',
            'thankful', 'blessed', 'lucky', 'fortunate', 'joyful', 'cheerful',
            'comfortable', 'peaceful', 'calm', 'relaxed', 'easy', 'simple', 'clear',
            'helpful', 'useful', 'valuable', 'worthy', 'important', 'significant'
        }
        
        self.negative_words = {
            'terrible', 'awful', 'horrible', 'bad', 'poor', 'worse', 'worst',
            'disappointing', 'frustrating', 'annoying', 'irritating', 'disgusting',
            'hate', 'dislike', 'despise', 'loathe', 'detest', 'angry', 'mad',
            'furious', 'upset', 'sad', 'depressed', 'miserable', 'unhappy',
            'disappointed', 'worried', 'concerned', 'anxious', 'stressed', 'nervous',
            'scared', 'afraid', 'fearful', 'terrified', 'panic', 'crisis', 'problem',
            'trouble', 'difficulty', 'hard', 'tough', 'challenging', 'struggle',
            'fail', 'failure', 'lose', 'loss', 'defeat', 'disaster', 'catastrophe',
            'tragic', 'tragedy', 'unfortunate', 'unlucky', 'cursed', 'doomed',
            'negative', 'pessimistic', 'hopeless', 'helpless', 'useless', 'worthless',
            'meaningless', 'pointless', 'stupid', 'foolish', 'ridiculous', 'absurd'
        }
        
        self.intensifiers = {
            'very': 1.5, 'extremely': 2.0, 'incredibly': 1.8, 'absolutely': 1.7,
            'completely': 1.6, 'totally': 1.5, 'really': 1.3, 'quite': 1.2,
            'rather': 1.1, 'somewhat': 0.8, 'slightly': 0.7, 'barely': 0.5
        }
        
        self.negators = {
            'not', 'no', 'never', 'nothing', 'nowhere', 'neither', 'nobody',
            'none', 'hardly', 'scarcely', 'barely', 'seldom', 'rarely'
        }
        
        self.word_pattern = re.compile(r'\b\w+\b')
    
    def preprocess_text(self, text: str) -> List[str]:
        """
        Preprocess text for sentiment analysis.
        
        Args:
            text: Input text to preprocess
            
        Returns:
            List of cleaned words
        """
        if not text:
            return []
        
        # Convert to lowercase and extract words
        words = self.word_pattern.findall(text.lower())
        return words
    
    def calculate_word_sentiment(self, word: str, position: int, 
                               words: List[str]) -> float:
        """
        Calculate sentiment score for a single word considering context.
        
        Args:
            word: The word to analyze
            position: Position of the word in the text
            words: List of all words in the text
            
        Returns:
            Sentiment score for the word
        """
        base_score = 0.0
        
        # Determine base sentiment
        if word in self.positive_words:
            base_score = 1.0
        elif word in self.negative_words:
            base_score = -1.0
        else:
            return 0.0
        
        # Check for intensifiers in the previous 2 words
        intensifier_multiplier = 1.0
        for i in range(max(0, position - 2), position):
            if i < len(words) and words[i] in self.intensifiers:
                intensifier_multiplier = max(intensifier_multiplier, 
                                           self.intensifiers[words[i]])
        
        # Check for negators in the previous 3 words
        negation_found = False
        for i in range(max(0, position - 3), position):
            if i < len(words) and words[i] in self.negators:
                negation_found = True
                break
        
        # Apply modifications
        score = base_score * intensifier_multiplier
        if negation_found:
            score *= -0.8  # Reverse and slightly dampen
        
        return score
    
    def analyze_sentiment(self, text: str) -> Dict[str, Any]:
        """
        Perform comprehensive sentiment analysis on text.
        
        Args:
            text: Input text to analyze
            
        Returns:
            Dictionary containing sentiment analysis results
        """
        if not text or not text.strip():
            return {
                'sentiment': 'neutral',
                'confidence': 0.0,
                'scores': {
                    'positive': 0.0,
                    'negative': 0.0,
                    'neutral': 1.0
                },
                'word_count': 0,
                'sentiment_words': []
            }
        
        words = self.preprocess_text(text)
        total_words = len(words)
        
        if total_words == 0:
            return {
                'sentiment': 'neutral',
                'confidence': 0.0,
                'scores': {
                    'positive': 0.0,
                    'negative': 0.0,
                    'neutral': 1.0
                },
                'word_count': 0,
                'sentiment_words': []
            }
        
        # Calculate sentiment scores
        sentiment_scores = []
        sentiment_words = []
        
        for i, word in enumerate(words):
            score = self.calculate_word_sentiment(word, i, words)
            if score != 0.0:
                sentiment_scores.append(score)
                sentiment_words.append({
                    'word': word,
                    'score': score,
                    'type': 'positive' if score > 0 else 'negative'
                })
        
        # Calculate overall metrics
        if not sentiment_scores:
            # No sentiment words found
            return {
                'sentiment': 'neutral',
                'confidence': 0.5,
                'scores': {
                    'positive': 0.0,
                    'negative': 0.0,
                    'neutral': 1.0
                },
                'word_count': total_words,
                'sentiment_words': []
            }
        
        # Calculate raw scores
        positive_score = sum(score for score in sentiment_scores if score > 0)
        negative_score = abs(sum(score for score in sentiment_scores if score < 0))
        total_sentiment_strength = positive_score + negative_score
        
        # Normalize scores
        if total_sentiment_strength > 0:
            positive_norm = positive_score / total_sentiment_strength
            negative_norm = negative_score / total_sentiment_strength
            neutral_norm = 1 - (len(sentiment_scores) / total_words)
            neutral_norm = max(0, neutral_norm)  # Ensure non-negative
        else:
            positive_norm = negative_norm = 0.0
            neutral_norm = 1.0
        
        # Determine overall sentiment
        if positive_norm > negative_norm:
            if positive_norm - negative_norm > 0.1:
                overall_sentiment = 'positive'
                confidence = positive_norm
            else:
                overall_sentiment = 'neutral'
                confidence = 0.5
        elif negative_norm > positive_norm:
            if negative_norm - positive_norm > 0.1:
                overall_sentiment = 'negative'
                confidence = negative_norm
            else:
                overall_sentiment = 'neutral'
                confidence = 0.5
        else:
            overall_sentiment = 'neutral'
            confidence = 0.5
        
        return {
            'sentiment': overall_sentiment,
            'confidence': confidence,
            'scores': {
                'positive': positive_norm,
                'negative': negative_norm,
                'neutral': neutral_norm
            },
            'word_count': total_words,
            'sentiment_words': sentiment_words[:10]  # Top 10 sentiment words
        }
    
    def analyze_sentences(self, text: str) -> List[Dict[str, Any]]:
        """
        Analyze sentiment for each sentence in the text.
        
        Args:
            text: Input text to analyze
            
        Returns:
            List of sentiment analysis results for each sentence
        """
        if not text or not text.strip():
            return []
        
        # Split into sentences (simple approach)
        sentence_pattern = re.compile(r'[.!?]+')
        sentences = sentence_pattern.split(text.strip())
        sentences = [s.strip() for s in sentences if s.strip()]
        
        results = []
        for i, sentence in enumerate(sentences):
            analysis = self.analyze_sentiment(sentence)
            analysis['sentence_number'] = i + 1
            analysis['sentence_text'] = sentence
            results.append(analysis)
        
        return results
    
    def get_emotion_indicators(self, text: str) -> Dict[str, List[str]]:
        """
        Identify specific emotion indicators in the text.
        
        Args:
            text: Input text to analyze
            
        Returns:
            Dictionary categorizing found emotion words
        """
        emotion_categories = {
            'joy': ['happy', 'joy', 'cheerful', 'delighted', 'thrilled', 'excited', 'elated'],
            'anger': ['angry', 'mad', 'furious', 'rage', 'irritated', 'annoyed', 'frustrated'],
            'sadness': ['sad', 'depressed', 'miserable', 'unhappy', 'melancholy', 'sorrowful'],
            'fear': ['scared', 'afraid', 'fearful', 'terrified', 'anxious', 'worried', 'nervous'],
            'surprise': ['surprised', 'amazed', 'astonished', 'shocked', 'stunned'],
            'disgust': ['disgusted', 'revolted', 'repulsed', 'sickened', 'nauseated']
        }
        
        words = self.preprocess_text(text)
        found_emotions = defaultdict(list)
        
        for word in words:
            for emotion, emotion_words in emotion_categories.items():
                if word in emotion_words:
                    found_emotions[emotion].append(word)
        
        return dict(found_emotions)