"""
Actor implementation for Screenplay pattern.
An Actor represents a user or system that can perform actions and ask questions.
"""
from typing import Dict, Any, List
from tests.screenplay.abilities.ability import Ability


class Actor:
    """
    An Actor represents a user or system that can perform actions and ask questions.
    Actors have abilities that define what they can do.
    """
    
    def __init__(self, name: str):
        self.name = name
        self.abilities: Dict[str, Ability] = {}
        self.notes: Dict[str, Any] = {}
    
    def can(self, ability: Ability) -> 'Actor':
        """
        Give the actor an ability.
        
        Args:
            ability: The ability to give to the actor
            
        Returns:
            The actor (for method chaining)
        """
        self.abilities[ability.__class__.__name__] = ability
        return self
    
    def attempts_to(self, task) -> Any:
        """
        Have the actor attempt to perform a task.
        
        Args:
            task: The task to perform
            
        Returns:
            The result of the task
        """
        return task.perform_as(self)
    
    def asks_for(self, question) -> Any:
        """
        Have the actor ask a question.
        
        Args:
            question: The question to ask
            
        Returns:
            The answer to the question
        """
        return question.answered_by(self)
    
    def remember(self, key: str, value: Any) -> 'Actor':
        """
        Remember something for later use.
        
        Args:
            key: The key to store the value under
            value: The value to remember
            
        Returns:
            The actor (for method chaining)
        """
        self.notes[key] = value
        return self
    
    def recall(self, key: str) -> Any:
        """
        Recall something that was previously remembered.
        
        Args:
            key: The key to recall
            
        Returns:
            The remembered value
        """
        return self.notes.get(key)
    
    def has_ability(self, ability_class) -> bool:
        """
        Check if the actor has a specific ability.
        
        Args:
            ability_class: The ability class to check for
            
        Returns:
            True if the actor has the ability, False otherwise
        """
        return ability_class.__name__ in self.abilities
    
    def get_ability(self, ability_class) -> Ability:
        """
        Get a specific ability from the actor.
        
        Args:
            ability_class: The ability class to get
            
        Returns:
            The ability instance
        """
        return self.abilities[ability_class.__name__]
    
    def __str__(self) -> str:
        return f"Actor({self.name})"
    
    def __repr__(self) -> str:
        return f"Actor(name='{self.name}', abilities={list(self.abilities.keys())})"