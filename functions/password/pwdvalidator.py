import re
from typing import Dict, Tuple


class PasswordValidator:
    """Password validation and strength assessment functionality."""
    
    @classmethod
    def validate(
        cls,
        password: str,
        min_length: int = 8,
        require_lowercase: bool = True,
        require_uppercase: bool = True,
        require_digits: bool = True,
        require_special: bool = True,
        max_length: int = 128
    ) -> Tuple[bool, Dict[str, bool]]:
        """
        Validate password against specified criteria.
        
        Args:
            password: Password to validate
            min_length: Minimum required length (default: 8)
            require_lowercase: Require lowercase letters (default: True)
            require_uppercase: Require uppercase letters (default: True)
            require_digits: Require digits (default: True)
            require_special: Require special characters (default: True)
            max_length: Maximum allowed length (default: 128)
        
        Returns:
            Tuple of (is_valid: bool, criteria_results: Dict[str, bool])
        """
        if not isinstance(password, str):
            raise TypeError("Password must be a string")
        
        criteria = {
            'length_ok': min_length <= len(password) <= max_length,
            'has_lowercase': cls._check_lowercase(password) if require_lowercase else True,
            'has_uppercase': cls._check_uppercase(password) if require_uppercase else True,
            'has_digits': cls._check_digits(password) if require_digits else True,
            'has_special': cls._check_special(password) if require_special else True,
            'no_whitespace': cls._check_no_whitespace(password)
        }
        
        is_valid = all(criteria.values())
        return is_valid, criteria
    
    @classmethod
    def get_strength(cls, password: str) -> Tuple[str, int]:
        """
        Evaluate password strength.
        
        Args:
            password: Password to evaluate
            
        Returns:
            Tuple of (strength_description: str, score: int)
        """
        if not isinstance(password, str):
            raise TypeError("Password must be a string")
        
        score = 0
        
        # Length scoring
        score += cls._score_length(password)
        
        # Character variety scoring
        score += cls._score_character_variety(password)
        
        # Complexity bonus
        if cls._has_high_diversity(password):
            score += 1
        
        strength = cls._get_strength_description(score)
        return strength, score
    
    @staticmethod
    def _check_lowercase(password: str) -> bool:
        return bool(re.search(r'[a-z]', password))
    
    @staticmethod
    def _check_uppercase(password: str) -> bool:
        return bool(re.search(r'[A-Z]', password))
    
    @staticmethod
    def _check_digits(password: str) -> bool:
        return bool(re.search(r'\d', password))
    
    @staticmethod
    def _check_special(password: str) -> bool:
        return bool(re.search(r'[!@#$%^&*()_+\-=\[\]{}|;:,.<>?]', password))
    
    @staticmethod
    def _check_no_whitespace(password: str) -> bool:
        return not any(char in password for char in [' ', '\t', '\n'])
    
    @staticmethod
    def _score_length(password: str) -> int:
        length = len(password)
        if length >= 16:
            return 3
        elif length >= 12:
            return 2
        elif length >= 8:
            return 1
        return 0
    
    @classmethod
    def _score_character_variety(cls, password: str) -> int:
        score = 0
        if cls._check_lowercase(password):
            score += 1
        if cls._check_uppercase(password):
            score += 1
        if cls._check_digits(password):
            score += 1
        if cls._check_special(password):
            score += 1
        return score
    
    @staticmethod
    def _has_high_diversity(password: str) -> bool:
        return len(set(password)) > len(password) * 0.7
    
    @staticmethod
    def _get_strength_description(score: int) -> str:
        if score >= 7:
            return "Very Strong"
        elif score >= 5:
            return "Strong"
        elif score >= 3:
            return "Medium"
        elif score >= 1:
            return "Weak"
        else:
            return "Very Weak"