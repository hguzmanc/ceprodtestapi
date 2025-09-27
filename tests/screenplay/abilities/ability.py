"""
Base ability class for Screenplay pattern.
Abilities define what an actor can do.
"""
from abc import ABC, abstractmethod
from typing import Any


class Ability(ABC):
    """
    Base class for all abilities.
    Abilities define what an actor can do.
    """
    
    @abstractmethod
    def perform(self, actor, *args, **kwargs) -> Any:
        """
        Perform the ability.
        
        Args:
            actor: The actor performing the ability
            *args: Positional arguments
            **kwargs: Keyword arguments
            
        Returns:
            The result of performing the ability
        """
        pass
    
    def __str__(self) -> str:
        return self.__class__.__name__
    
    def __repr__(self) -> str:
        return f"{self.__class__.__name__}()"