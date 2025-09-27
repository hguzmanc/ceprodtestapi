"""
Base question class for Screenplay pattern.
Questions represent queries that an actor can ask.
"""
from abc import ABC, abstractmethod
from typing import Any
from ..actors.actor import Actor


class Question(ABC):
    """
    Base class for all questions.
    Questions represent queries that an actor can ask.
    """
    
    @abstractmethod
    def answered_by(self, actor: Actor) -> Any:
        """
        Get the answer to the question from the given actor.
        
        Args:
            actor: The actor answering the question
            
        Returns:
            The answer to the question
        """
        pass
    
    def __str__(self) -> str:
        return self.__class__.__name__
    
    def __repr__(self) -> str:
        return f"{self.__class__.__name__}()"