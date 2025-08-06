import random
import string
from typing import List


class PasswordGenerator:
    """Core password generation functionality."""
    
    # Character sets
    LOWERCASE = string.ascii_lowercase
    UPPERCASE = string.ascii_uppercase
    DIGITS = string.digits
    SPECIAL_CHARS = "!@#$%^&*()_+-=[]{}|;:,.<>?"
    
    @classmethod
    def generate(
        cls,
        length: int = 12,
        include_lowercase: bool = True,
        include_uppercase: bool = True,
        include_digits: bool = True,
        include_special: bool = True,
        exclude_ambiguous: bool = False
    ) -> str:
        """
        Generate a random password with specified criteria.
        
        Args:
            length: Password length (default: 12)
            include_lowercase: Include lowercase letters (default: True)
            include_uppercase: Include uppercase letters (default: True)
            include_digits: Include digits (default: True)
            include_special: Include special characters (default: True)
            exclude_ambiguous: Exclude ambiguous characters (default: False)
        
        Returns:
            Generated password string
        """
        if length < 1:
            raise ValueError("Password length must be at least 1")
        
        char_pool = ""
        guaranteed_chars = []
        
        if include_lowercase:
            chars = cls._filter_ambiguous(cls.LOWERCASE, exclude_ambiguous, ['l', 'o'])
            char_pool += chars
            guaranteed_chars.append(random.choice(chars))
        
        if include_uppercase:
            chars = cls._filter_ambiguous(cls.UPPERCASE, exclude_ambiguous, ['I', 'O'])
            char_pool += chars
            guaranteed_chars.append(random.choice(chars))
        
        if include_digits:
            chars = cls._filter_ambiguous(cls.DIGITS, exclude_ambiguous, ['0', '1'])
            char_pool += chars
            guaranteed_chars.append(random.choice(chars))
        
        if include_special:
            char_pool += cls.SPECIAL_CHARS
            guaranteed_chars.append(random.choice(cls.SPECIAL_CHARS))
        
        if not char_pool:
            raise ValueError("At least one character type must be selected")
        
        # Generate remaining characters
        password_chars = guaranteed_chars.copy()
        remaining_length = length - len(guaranteed_chars)
        
        for _ in range(remaining_length):
            password_chars.append(random.choice(char_pool))
        
        random.shuffle(password_chars)
        return ''.join(password_chars)
    
    @staticmethod
    def _filter_ambiguous(chars: str, exclude: bool, ambiguous_chars: List[str]) -> str:
        """Filter out ambiguous characters if requested."""
        if exclude:
            for char in ambiguous_chars:
                chars = chars.replace(char, '')
        return chars