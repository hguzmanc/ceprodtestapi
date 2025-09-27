"""
Base task class for Screenplay pattern.
Tasks represent actions that an actor can perform.
"""
from abc import ABC, abstractmethod
from typing import Any
from ..actors.actor import Actor


class Task(ABC):
    """
    Base class for all tasks.
    Tasks represent actions that an actor can perform.
    """
    
    @abstractmethod
    def perform_as(self, actor: Actor) -> Any:
        """
        Perform the task as the given actor.
        
        Args:
            actor: The actor performing the task
            
        Returns:
            The result of performing the task
        """
        pass
    
    def __str__(self) -> str:
        return self.__class__.__name__
    
    def __repr__(self) -> str:
        return f"{self.__class__.__name__}()"