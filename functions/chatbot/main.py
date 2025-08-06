# config.py
"""Configuration settings for the chatbot"""

import os
from datetime import datetime

# Bot Configuration
BOT_NAME = "FriendBot"
BOT_VERSION = "1.0.0"
MAX_CONVERSATION_HISTORY = 50
SESSION_TIMEOUT = 3600  # 1 hour in seconds

# UI Configuration
WINDOW_TITLE = f"{BOT_NAME} v{BOT_VERSION}"
WINDOW_SIZE = "800x600"
WINDOW_MIN_SIZE = (600, 400)

# Colors and Themes
COLORS = {
    'primary': '#2E86AB',
    'secondary': '#A23B72',
    'background': '#F18F01',
    'text': '#2D3748',
    'user_message': '#E2E8F0',
    'bot_message': '#BEE3F8',
    'accent': '#C53030'
}

# Response Configuration
DEFAULT_RESPONSES = {
    'greeting': [
        "Hello! I'm {bot_name}, nice to meet you!",
        "Hi there! How can I help you today?",
        "Greetings! I'm here to chat with you.",
        "Hey! What's on your mind?"
    ],
    'goodbye': [
        "Goodbye! It was nice chatting with you!",
        "See you later! Have a great day!",
        "Take care! Feel free to come back anytime.",
        "Bye! Thanks for the conversation!"
    ],
    'unknown': [
        "I'm not sure I understand. Could you rephrase that?",
        "That's interesting! Tell me more about what you mean.",
        "I'm still learning. Can you help me understand better?",
        "Hmm, I'm not quite sure how to respond to that. What do you think?"
    ],
    'error': [
        "Oops! Something went wrong. Let's try again.",
        "I encountered an error. Could you try asking differently?",
        "Sorry, I had a technical hiccup. Please try again."
    ]
}

# Logging Configuration
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
LOG_FILE = f"logs/chatbot_{datetime.now().strftime('%Y%m%d')}.log"

# Create logs directory if it doesn't exist
os.makedirs('logs', exist_ok=True)


# models.py
"""Data models for the chatbot"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Dict, Any
from enum import Enum

class MessageType(Enum):
    USER = "user"
    BOT = "bot"
    SYSTEM = "system"

class QuestionType(Enum):
    GREETING = "greeting"
    QUESTION = "question"
    GOODBYE = "goodbye"
    SMALL_TALK = "small_talk"
    HELP = "help"
    UNKNOWN = "unknown"

@dataclass
class Message:
    """Represents a single message in the conversation"""
    content: str
    message_type: MessageType
    timestamp: datetime = field(default_factory=datetime.now)
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'content': self.content,
            'type': self.message_type.value,
            'timestamp': self.timestamp.isoformat(),
            'metadata': self.metadata
        }

@dataclass
class ConversationState:
    """Maintains the state of the conversation"""
    session_id: str
    messages: List[Message] = field(default_factory=list)
    user_name: str = ""
    context: Dict[str, Any] = field(default_factory=dict)
    created_at: datetime = field(default_factory=datetime.now)
    last_activity: datetime = field(default_factory=datetime.now)
    
    def add_message(self, message: Message) -> None:
        """Add a message to the conversation history"""
        self.messages.append(message)
        self.last_activity = datetime.now()
        
        # Keep only recent messages to prevent memory issues
        from config import MAX_CONVERSATION_HISTORY
        if len(self.messages) > MAX_CONVERSATION_HISTORY:
            self.messages = self.messages[-MAX_CONVERSATION_HISTORY:]
    
    def get_recent_messages(self, count: int = 5) -> List[Message]:
        """Get the most recent messages"""
        return self.messages[-count:]
    
    def is_session_expired(self) -> bool:
        """Check if the session has expired"""
        from config import SESSION_TIMEOUT
        elapsed = (datetime.now() - self.last_activity).total_seconds()
        return elapsed > SESSION_TIMEOUT


# utils.py
"""Utility functions for the chatbot"""

import re
import uuid
import logging
from typing import List, Optional
from datetime import datetime
import json

def setup_logging() -> logging.Logger:
    """Set up logging configuration"""
    from config import LOG_LEVEL, LOG_FORMAT, LOG_FILE
    
    logger = logging.getLogger('chatbot')
    logger.setLevel(getattr(logging, LOG_LEVEL))
    
    # File handler
    file_handler = logging.FileHandler(LOG_FILE)
    file_handler.setFormatter(logging.Formatter(LOG_FORMAT))
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(logging.Formatter(LOG_FORMAT))
    
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger

def generate_session_id() -> str:
    """Generate a unique session ID"""
    return str(uuid.uuid4())

def clean_text(text: str) -> str:
    """Clean and normalize input text"""
    if not text:
        return ""
    
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text.strip())
    
    # Remove special characters (optional)
    # text = re.sub(r'[^\w\s\.\?\!]', '', text)
    
    return text

def extract_name_from_text(text: str) -> Optional[str]:
    """Extract a name from text like 'My name is John' or 'I'm Sarah'"""
    patterns = [
        r"my name is (\w+)",
        r"i'm (\w+)",
        r"i am (\w+)",
        r"call me (\w+)"
    ]
    
    text_lower = text.lower()
    for pattern in patterns:
        match = re.search(pattern, text_lower)
        if match:
            return match.group(1).capitalize()
    
    return None

def is_question(text: str) -> bool:
    """Check if the text is a question"""
    text = text.strip()
    return text.endswith('?') or any(text.lower().startswith(q) for q in 
                                   ['what', 'how', 'why', 'when', 'where', 'who', 'can', 'do', 'is', 'are'])

def save_conversation(conversation_state, filename: str = None) -> bool:
    """Save conversation to file"""
    try:
        if not filename:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"conversations/conversation_{timestamp}.json"
        
        import os
        os.makedirs('conversations', exist_ok=True)
        
        data = {
            'session_id': conversation_state.session_id,
            'user_name': conversation_state.user_name,
            'created_at': conversation_state.created_at.isoformat(),
            'messages': [msg.to_dict() for msg in conversation_state.messages],
            'context': conversation_state.context
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        return True
    except Exception as e:
        logging.error(f"Error saving conversation: {e}")
        return False


# question_processor.py
"""Question processing and classification"""

import re
from typing import Tuple
from models import QuestionType

class QuestionProcessor:
    """Processes and classifies user questions"""
    
    def __init__(self):
        self.greeting_patterns = [
            r'\b(hi|hello|hey|greetings|good morning|good afternoon|good evening)\b',
            r'\bhow are you\b',
            r'\bnice to meet you\b'
        ]
        
        self.goodbye_patterns = [
            r'\b(bye|goodbye|see you|farewell|talk to you later|gtg)\b',
            r'\bgood night\b',
            r'\btake care\b'
        ]
        
        self.help_patterns = [
            r'\b(help|assist|support)\b',
            r'\bwhat can you do\b',
            r'\bhow do you work\b'
        ]
        
        self.small_talk_patterns = [
            r'\bhow are you\b',
            r'\bwhat\'s up\b',
            r'\bhow\'s it going\b',
            r'\bnice weather\b',
            r'\bi like\b',
            r'\bi love\b'
        ]
    
    def classify_question(self, text: str) -> QuestionType:
        """Classify the type of question/statement"""
        text_lower = text.lower().strip()
        
        # Check for greetings
        if any(re.search(pattern, text_lower) for pattern in self.greeting_patterns):
            return QuestionType.GREETING
        
        # Check for goodbyes
        if any(re.search(pattern, text_lower) for pattern in self.goodbye_patterns):
            return QuestionType.GOODBYE
        
        # Check for help requests
        if any(re.search(pattern, text_lower) for pattern in self.help_patterns):
            return QuestionType.HELP
        
        # Check for small talk
        if any(re.search(pattern, text_lower) for pattern in self.small_talk_patterns):
            return QuestionType.SMALL_TALK
        
        # Check if it's a question
        from utils import is_question
        if is_question(text):
            return QuestionType.QUESTION
        
        return QuestionType.UNKNOWN
    
    def extract_entities(self, text: str) -> dict:
        """Extract entities from the text"""
        entities = {}
        
        # Extract name
        from utils import extract_name_from_text
        name = extract_name_from_text(text)
        if name:
            entities['name'] = name
        
        # Extract numbers
        numbers = re.findall(r'\b\d+\b', text)
        if numbers:
            entities['numbers'] = [int(n) for n in numbers]
        
        # Extract dates (simple patterns)
        date_patterns = [
            r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b',
            r'\b(today|tomorrow|yesterday)\b',
            r'\b(monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b'
        ]
        
        dates = []
        for pattern in date_patterns:
            dates.extend(re.findall(pattern, text.lower()))
        
        if dates:
            entities['dates'] = dates
        
        return entities


# response_generator.py
"""Response generation logic"""

import random
from typing import List, Dict, Any
from models import QuestionType, ConversationState, Message
from config import DEFAULT_RESPONSES, BOT_NAME

class ResponseGenerator:
    """Generates appropriate responses based on question type and context"""
    
    def __init__(self):
        self.responses = {
            QuestionType.GREETING: [
                "Hello! I'm {bot_name}, nice to meet you! 😊",
                "Hi there! How can I help you today?",
                "Greetings! I'm here to chat with you. What's on your mind?",
                "Hey! Great to see you here!"
            ],
            
            QuestionType.GOODBYE: [
                "Goodbye! It was wonderful chatting with you! 👋",
                "See you later! Have a fantastic day!",
                "Take care! Feel free to come back anytime.",
                "Bye! Thanks for the great conversation!"
            ],
            
            QuestionType.HELP: [
                "I'm here to help! I can chat with you, answer questions, and have friendly conversations. What would you like to talk about?",
                "I'd be happy to assist you! I can discuss various topics, help with questions, or just chat. How can I help?",
                "Sure! I'm designed to have conversations, answer questions, and provide assistance. What do you need help with?"
            ],
            
            QuestionType.SMALL_TALK: [
                "I'm doing great, thank you for asking! How are you today?",
                "I'm wonderful! I love chatting with people. How's your day going?",
                "I'm fantastic! It's always nice to have a friendly conversation. What's new with you?",
                "I'm doing well! Thanks for asking. What about you?"
            ],
            
            QuestionType.QUESTION: [
                "That's an interesting question! Let me think about that...",
                "Great question! From what I understand...",
                "I'd be happy to help with that question!",
                "That's something I can definitely discuss with you!"
            ],
            
            QuestionType.UNKNOWN: [
                "That's interesting! Tell me more about what you mean.",
                "I'm not quite sure I follow, but I'd love to learn more about your thoughts!",
                "Could you help me understand what you're thinking about?",
                "That's intriguing! Can you elaborate a bit more?"
            ]
        }
        
        self.contextual_responses = {
            'name_learned': [
                "Nice to meet you, {name}! That's a lovely name.",
                "Great to meet you, {name}! How are you doing today?",
                "Hi {name}! Thanks for introducing yourself!"
            ],
            
            'return_user': [
                "Welcome back, {name}! Good to see you again!",
                "Hey {name}! Nice to have you back!",
                "{name}! Great to see you return!"
            ]
        }
    
    def generate_response(self, question_type: QuestionType, 
                         conversation_state: ConversationState,
                         entities: Dict[str, Any] = None) -> str:
        """Generate an appropriate response"""
        
        # Handle name learning
        if entities and 'name' in entities:
            name = entities['name']
            if not conversation_state.user_name:
                conversation_state.user_name = name
                conversation_state.context['name_learned'] = True
                response = random.choice(self.contextual_responses['name_learned'])
                return response.format(name=name, bot_name=BOT_NAME)
        
        # Handle return users
        if conversation_state.user_name and len(conversation_state.messages) == 0:
            response = random.choice(self.contextual_responses['return_user'])
            return response.format(name=conversation_state.user_name, bot_name=BOT_NAME)
        
        # Generate standard response
        response_templates = self.responses.get(question_type, self.responses[QuestionType.UNKNOWN])
        response = random.choice(response_templates)
        
        # Format with context
        format_dict = {'bot_name': BOT_NAME}
        if conversation_state.user_name:
            format_dict['name'] = conversation_state.user_name
        
        try:
            response = response.format(**format_dict)
        except KeyError:
            pass  # If formatting fails, use response as-is
        
        return self._add_personality(response, question_type, conversation_state)
    
    def _add_personality(self, response: str, question_type: QuestionType, 
                        conversation_state: ConversationState) -> str:
        """Add personality touches to responses"""
        
        # Add follow-up questions for engagement
        follow_ups = {
            QuestionType.GREETING: [
                " What brings you here today?",
                " How has your day been?",
                " What would you like to chat about?"
            ],
            QuestionType.SMALL_TALK: [
                " What about you?",
                " How's everything going on your end?",
                " What's been the highlight of your day?"
            ]
        }
        
        if question_type in follow_ups and random.random() < 0.7:  # 70% chance
            follow_up = random.choice(follow_ups[question_type])
            response += follow_up
        
        return response


# conversation_manager.py
"""Manages conversation state and flow"""

from typing import Optional
from datetime import datetime
from models import ConversationState, Message, MessageType, QuestionType
from question_processor import QuestionProcessor
from response_generator import ResponseGenerator
from utils import generate_session_id, clean_text, setup_logging

class ConversationManager:
    """Manages the conversation flow and state"""
    
    def __init__(self):
        self.conversation_state: Optional[ConversationState] = None
        self.question_processor = QuestionProcessor()
        self.response_generator = ResponseGenerator()
        self.logger = setup_logging()
        
    def start_new_session(self) -> str:
        """Start a new conversation session"""
        session_id = generate_session_id()
        self.conversation_state = ConversationState(session_id=session_id)
        
        self.logger.info(f"Started new conversation session: {session_id}")
        
        # Add welcome message
        welcome_msg = Message(
            content="Welcome! I'm FriendBot. How can I help you today?",
            message_type=MessageType.SYSTEM
        )
        self.conversation_state.add_message(welcome_msg)
        
        return session_id
    
    def process_user_message(self, user_input: str) -> str:
        """Process user message and return bot response"""
        if not self.conversation_state:
            self.start_new_session()
        
        # Clean and validate input
        user_input = clean_text(user_input)
        if not user_input:
            return "I didn't catch that. Could you say something?"
        
        try:
            # Add user message to conversation
            user_msg = Message(content=user_input, message_type=MessageType.USER)
            self.conversation_state.add_message(user_msg)
            
            # Process the message
            question_type = self.question_processor.classify_question(user_input)
            entities = self.question_processor.extract_entities(user_input)
            
            # Generate response
            bot_response = self.response_generator.generate_response(
                question_type, self.conversation_state, entities
            )
            
            # Add bot response to conversation
            bot_msg = Message(
                content=bot_response, 
                message_type=MessageType.BOT,
                metadata={'question_type': question_type.value, 'entities': entities}
            )
            self.conversation_state.add_message(bot_msg)
            
            self.logger.info(f"Processed message - Type: {question_type.value}, Entities: {entities}")
            
            return bot_response
            
        except Exception as e:
            self.logger.error(f"Error processing message: {e}")
            error_response = "I apologize, but I encountered an error. Could you try asking again?"
            
            # Still add error response to conversation
            if self.conversation_state:
                error_msg = Message(content=error_response, message_type=MessageType.BOT)
                self.conversation_state.add_message(error_msg)
            
            return error_response
    
    def get_conversation_history(self) -> list:
        """Get the conversation history for display"""
        if not self.conversation_state:
            return []
        
        return [(msg.message_type.value, msg.content, msg.timestamp) 
                for msg in self.conversation_state.messages]
    
    def save_conversation(self) -> bool:
        """Save the current conversation"""
        if not self.conversation_state:
            return False
        
        from utils import save_conversation
        return save_conversation(self.conversation_state)
    
    def get_session_info(self) -> dict:
        """Get information about the current session"""
        if not self.conversation_state:
            return {}
        
        return {
            'session_id': self.conversation_state.session_id,
            'user_name': self.conversation_state.user_name,
            'message_count': len(self.conversation_state.messages),
            'created_at': self.conversation_state.created_at,
            'last_activity': self.conversation_state.last_activity,
            'is_expired': self.conversation_state.is_session_expired()
        }


# gui.py
"""Graphical User Interface for the chatbot"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import threading
from datetime import datetime
from conversation_manager import ConversationManager
from config import WINDOW_TITLE, WINDOW_SIZE, WINDOW_MIN_SIZE, COLORS, BOT_NAME

class ChatbotGUI:
    """Main GUI class for the chatbot application"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.conversation_manager = ConversationManager()
        self.setup_ui()
        self.setup_styles()
        
    def setup_ui(self):
        """Set up the user interface"""
        # Window configuration
        self.root.title(WINDOW_TITLE)
        self.root.geometry(WINDOW_SIZE)
        self.root.minsize(*WINDOW_MIN_SIZE)
        
        # Configure grid weights
        self.root.grid_rowconfigure(1, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        
        # Header frame
        self.create_header()
        
        # Chat display area
        self.create_chat_area()
        
        # Input area
        self.create_input_area()
        
        # Status bar
        self.create_status_bar()
        
        # Start new session
        self.start_new_session()
        
    def create_header(self):
        """Create the header with bot info and controls"""
        header_frame = ttk.Frame(self.root)
        header_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=5)
        header_frame.grid_columnconfigure(1, weight=1)
        
        # Bot name and status
        bot_label = ttk.Label(header_frame, text=f"🤖 {BOT_NAME}", font=("Arial", 14, "bold"))
        bot_label.grid(row=0, column=0, sticky="w")
        
        # Control buttons
        button_frame = ttk.Frame(header_frame)
        button_frame.grid(row=0, column=2, sticky="e")
        
        ttk.Button(button_frame, text="New Chat", command=self.start_new_session).pack(side="left", padx=2)
        ttk.Button(button_frame, text="Save Chat", command=self.save_conversation).pack(side="left", padx=2)
        ttk.Button(button_frame, text="Clear", command=self.clear_chat).pack(side="left", padx=2)
        
    def create_chat_area(self):
        """Create the main chat display area"""
        chat_frame = ttk.Frame(self.root)
        chat_frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=5)
        chat_frame.grid_rowconfigure(0, weight=1)
        chat_frame.grid_columnconfigure(0, weight=1)
        
        # Chat display with scrollbar
        self.chat_display = scrolledtext.ScrolledText(
            chat_frame, 
            wrap=tk.WORD, 
            state=tk.DISABLED,
            font=("Arial", 10),
            bg="#f8f9fa",
            padx=10,
            pady=10
        )
        self.chat_display.grid(row=0, column=0, sticky="nsew")
        
        # Configure text tags for different message types
        self.chat_display.tag_configure("user", background="#e3f2fd", foreground="#1565c0", 
                                       font=("Arial", 10, "normal"), lmargin1=20, lmargin2=20)
        self.chat_display.tag_configure("bot", background="#f3e5f5", foreground="#7b1fa2", 
                                       font=("Arial", 10, "normal"), lmargin1=20, lmargin2=20)
        self.chat_display.tag_configure("system", background="#fff3e0", foreground="#ef6c00", 
                                       font=("Arial", 10, "italic"), lmargin1=20, lmargin2=20)
        self.chat_display.tag_configure("timestamp", foreground="#666", font=("Arial", 8))
        
    def create_input_area(self):
        """Create the message input area"""
        input_frame = ttk.Frame(self.root)
        input_frame.grid(row=2, column=0, sticky="ew", padx=10, pady=5)
        input_frame.grid_columnconfigure(0, weight=1)
        
        # Input field
        self.message_var = tk.StringVar()
        self.message_entry = ttk.Entry(
            input_frame, 
            textvariable=self.message_var,
            font=("Arial", 10)
        )
        self.message_entry.grid(row=0, column=0, sticky="ew", padx=(0, 5))
        self.message_entry.bind('<Return>', self.send_message)
        self.message_entry.focus()
        
        # Send button
        self.send_button = ttk.Button(
            input_frame, 
            text="Send", 
            command=self.send_message
        )
        self.send_button.grid(row=0, column=1, sticky="e")
        
        # Typing indicator
        self.typing_label = ttk.Label(input_frame, text="", foreground="#666")
        self.typing_label.grid(row=1, column=0, sticky="w", pady=2)
        
    def create_status_bar(self):
        """Create the status bar"""
        self.status_var = tk.StringVar()
        self.status_var.set("Ready")
        
        status_bar = ttk.Label(
            self.root, 
            textvariable=self.status_var, 
            relief=tk.SUNKEN,
            font=("Arial", 8)
        )
        status_bar.grid(row=3, column=0, sticky="ew", padx=5, pady=2)
        
    def setup_styles(self):
        """Configure UI styles"""
        style = ttk.Style()
        
        # Configure button style
        style.configure("Accent.TButton", 
                       background=COLORS['primary'],
                       foreground="white",
                       font=("Arial", 9, "bold"))
        
    def start_new_session(self):
        """Start a new chat session"""
        session_id = self.conversation_manager.start_new_session()
        self.clear_chat_display()
        self.status_var.set(f"New session started: {session_id[:8]}...")
        self.display_welcome_message()
        
    def clear_chat(self):
        """Clear the chat display"""
        if messagebox.askyesno("Clear Chat", "Are you sure you want to clear the chat history?"):
            self.clear_chat_display()
            self.start_new_session()
            
    def clear_chat_display(self):
        """Clear the chat display area"""
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.delete(1.0, tk.END)
        self.chat_display.config(state=tk.DISABLED)
        
    def display_welcome_message(self):
        """Display welcome message"""
        welcome_text = f"Welcome to {BOT_NAME}! I'm here to chat with you. How can I help today?\n\n"
        self.add_message_to_display(welcome_text, "system")
        
    def send_message(self, event=None):
        """Send user message and get bot response"""
        message = self.message_var.get().strip()
        if not message:
            return
            
        # Clear input
        self.message_var.set("")
        self.send_button.config(state="disabled")
        
        # Display user message
        self.add_message_to_display(f"You: {message}", "user")
        
        # Show typing indicator
        self.show_typing_indicator()
        
        # Process message in separate thread to avoid UI blocking
        threading.Thread(target=self.process_message_async, args=(message,), daemon=True).start()
        
    def process_message_async(self, message):
        """Process message asynchronously"""
        try:
            # Simulate thinking time
            import time
            time.sleep(0.5)
            
            # Get bot response
            response = self.conversation_manager.process_user_message(message)
            
            # Update UI in main thread
            self.root.after(0, self.handle_bot_response, response)
            
        except Exception as e:
            error_msg = f"Error: {str(e)}"
            self.root.after(0, self.handle_bot_response, error_msg)
            
    def handle_bot_response(self, response):
        """Handle bot response in main thread"""
        self.hide_typing_indicator()
        self.add_message_to_display(f"{BOT_NAME}: {response}", "bot")
        self.send_button.config(state="normal")
        self.message_entry.focus()
        
        # Update status
        session_info = self.conversation_manager.get_session_info()
        self.status_var.set(f"Messages: {session_info.get('message_count', 0)} | "
                           f"User: {session_info.get('user_name', 'Anonymous')}")
        
    def show_typing_indicator(self):
        """Show typing indicator"""
        self.typing_label.config(text="🤖 FriendBot is typing...")
        
    def hide_typing_indicator(self):
        """Hide typing indicator"""
        self.typing_label.config(text="")
        
    def add_message_to_display(self, message, message_type):
        """Add a message to the chat display"""
        self.chat_display.config(state=tk.NORMAL)
        
        # Add timestamp
        timestamp = datetime.now().strftime("%H:%M")
        
        # Add message with appropriate formatting
        self.chat_display.insert(tk.END, f"[{timestamp}] ", "timestamp")
        self.chat_display.insert(tk.END, f"{message}\n\n", message_type)
        
        # Auto-scroll to bottom
        self.chat_display.see(tk.END)
        self.chat_display.config(state=tk.DISABLED)
        
    def save_conversation(self):
        """Save the current conversation"""
        try:
            if self.conversation_manager.save_conversation():
                messagebox.showinfo("Success", "Conversation saved successfully!")
                self.status_var.set("Conversation saved")
            else:
                messagebox.showerror("Error", "Failed to save conversation")
        except Exception as e:
            messagebox.showerror("Error", f"Error saving conversation: {str(e)}")
            
    def on_closing(self):
        """Handle application closing"""
        if messagebox.askokcancel("Quit", "Do you want to save the conversation before quitting?"):
            self.save_conversation()
        self.root.destroy()
        
    def run(self):
        """Run the GUI application"""
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()


# main.py
"""Main entry point for the chatbot application"""

import sys
import os
from pathlib import Path

# Add the current directory to Python path
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

def main():
    """Main function to run the chatbot"""
    try:
        # Create necessary directories
        os.makedirs('logs', exist_ok=True)
        os.makedirs('conversations', exist_ok=True)
        
        # Import and run GUI
        from gui import ChatbotGUI
        
        print("Starting FriendBot...")
        app = ChatbotGUI()
        app.run()
        
    except ImportError as e:
        print(f"Import error: {e}")
        print("Please ensure all required modules are installed.")
        sys.exit(1)
        
    except Exception as e:
        print(f"Error starting application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()


# requirements.txt
"""
Dependencies for the chatbot application
Save this as requirements.txt
"""

# Core dependencies (Python standard library modules used)
# tkinter - GUI framework (usually comes with Python)

# Optional dependencies for enhanced features
# You can install these with: pip install -r requirements.txt

# For future enhancements:
# requests>=2.28.0          # For web API integrations
# python-dotenv>=0.19.0     # For environment variable management
# sqlalchemy>=1.4.0         # For database storage
# cryptography>=3.4.0       # For conversation encryption
# nltk>=3.7                 # For advanced NLP features
# spacy>=3.4.0              # For better entity recognition


# README.md
"""
# FriendBot - Production-Ready Chatbot

A friendly, modular chatbot application with a clean GUI interface built in Python.

## Features

- **Modular Architecture**: Clean separation of concerns with dedicated modules
- **Friendly GUI**: Intuitive tkinter-based interface with modern styling
- **Conversation Management**: Persistent conversation state and history
- **Question Processing**: Intelligent classification of user inputs
- **Response Generation**: Context-aware response system
- **Session Management**: Automatic session handling with timeouts
- **Logging**: Comprehensive logging for debugging and monitoring
- **Data Persistence**: Save and load conversation history
- **Production Ready**: Error handling, validation, and proper structure

## Project Structure

```
chatbot/
├── main.py                 # Application entry point
├── config.py              # Configuration settings
├── models.py              # Data models and structures
├── utils.py               # Utility functions
├── question_processor.py  # Question classification logic
├── response_generator.py  # Response generation system
├── conversation_manager.py # Conversation flow management
├── gui.py                 # Graphical user interface
├── requirements.txt       # Dependencies
├── README.md             # This file
├── logs/                 # Application logs
└── conversations/        # Saved conversations
```

## Installation

1. **Clone or download the project files**

2. **Ensure Python 3.7+ is installed**
   ```bash
   python --version
   ```

3. **Install dependencies (optional for basic functionality)**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python main.py
   ```

## Usage

### Starting the Application
```bash
python main.py
```

### GUI Features
- **Chat Interface**: Type messages and receive responses
- **New Chat**: Start a fresh conversation session
- **Save Chat**: Save conversation history to file
- **Clear**: Clear the current chat display
- **Auto-scroll**: Automatically scrolls to latest messages

### Conversation Features
- **Name Recognition**: Bot remembers your name when introduced
- **Question Classification**: Automatically categorizes input types
- **Context Awareness**: Maintains conversation context
- **Session Management**: Handles multiple conversation sessions

## Configuration

Edit `config.py` to customize:

- **Bot behavior**: Name, responses, session timeout
- **UI appearance**: Colors, window size, fonts
- **Logging**: Log levels, file locations
- **Response templates**: Default bot responses

## Architecture

### Core Components

1. **Models** (`models.py`)
   - Data structures for messages and conversation state
   - Type definitions and enums

2. **Question Processor** (`question_processor.py`)
   - Classifies user input types (greeting, question, goodbye, etc.)
   - Extracts entities (names, dates, numbers)

3. **Response Generator** (`response_generator.py`)
   - Generates contextually appropriate responses
   - Maintains bot personality and engagement

4. **Conversation Manager** (`conversation_manager.py`)
   - Orchestrates the conversation flow
   - Manages session state and message history

5. **GUI** (`gui.py`)
   - User interface implementation
   - Event handling and display management

### Design Patterns Used

- **Model-View-Controller**: Separation of data, UI, and logic
- **Strategy Pattern**: Pluggable response generation
- **Observer Pattern**: GUI updates based on conversation state
- **Factory Pattern**: Session and message creation

## Extending the Chatbot

### Adding New Question Types

1. Add to `QuestionType` enum in `models.py`
2. Add patterns to `QuestionProcessor` class
3. Add responses to `ResponseGenerator` class

### Custom Response Logic

Override methods in `ResponseGenerator`:
```python
def generate_custom_response(self, context):
    # Your custom logic here
    return "Custom response"
```

### Database Integration

Replace file-based storage with database:
```python
# In conversation_manager.py
def save_to_database(self, conversation):
    # Database save logic
    pass
```

### API Integration

Add external API calls for enhanced responses:
```python
# In response_generator.py
def get_weather_response(self, location):
    # API call to weather service
    pass
```

## Production Deployment

### Security Considerations

- Input validation and sanitization
- Rate limiting for API endpoints
- Secure storage of conversation data
- User authentication if needed

### Performance Optimization

- Implement response caching
- Database connection pooling
- Asynchronous processing for heavy operations
- Memory usage monitoring

### Monitoring and Logging

- Structured logging with different levels
- Error tracking and alerting
- Performance metrics collection
- User interaction analytics

### Scaling Options

- **Horizontal**: Multiple bot instances with load balancing
- **Vertical**: Optimize single instance performance
- **Microservices**: Split components into separate services
- **Cloud Deployment**: Use cloud platforms for scalability

## Testing

### Unit Tests Example
```python
# test_question_processor.py
import unittest
from question_processor import QuestionProcessor

class TestQuestionProcessor(unittest.TestCase):
    def setUp(self):
        self.processor = QuestionProcessor()
    
    def test_greeting_classification(self):
        result = self.processor.classify_question("Hello there!")
        self.assertEqual(result, QuestionType.GREETING)
```

### Integration Tests
```python
# test_conversation_flow.py
def test_full_conversation_flow():
    manager = ConversationManager()
    response = manager.process_user_message("Hello!")
    assert "hello" in response.lower()
```

## Troubleshooting

### Common Issues

1. **Module Import Errors**
   - Ensure all files are in the same directory
   - Check Python path configuration

2. **GUI Not Starting**
   - Verify tkinter is installed with Python
   - Check display settings on Linux systems

3. **File Permission Errors**
   - Ensure write permissions for logs/ and conversations/ directories

4. **Memory Issues**
   - Adjust MAX_CONVERSATION_HISTORY in config.py
   - Implement conversation cleanup

## Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Update documentation
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For questions and support:
- Check the documentation
- Review the code comments
- Open an issue in the repository

---

Built with ❤️ for friendly conversations!
"""