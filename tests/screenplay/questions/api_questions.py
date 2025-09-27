"""
API automation questions for Screenplay pattern.
"""
from ..questions.question import Question
from ..actors.actor import Actor
from typing import Optional, Dict, Any, Union
import requests
import json


class ResponseStatus(Question):
    """
    Question to get the HTTP response status code.
    """
    
    def __init__(self, response: requests.Response):
        self.response = response
    
    def answered_by(self, actor: Actor) -> int:
        """
        Get the response status code.
        """
        return self.response.status_code


class ResponseHeaders(Question):
    """
    Question to get the HTTP response headers.
    """
    
    def __init__(self, response: requests.Response):
        self.response = response
    
    def answered_by(self, actor: Actor) -> Dict[str, str]:
        """
        Get the response headers.
        """
        return dict(self.response.headers)


class ResponseJson(Question):
    """
    Question to get the JSON response data.
    """
    
    def __init__(self, response: requests.Response):
        self.response = response
    
    def answered_by(self, actor: Actor) -> Dict[str, Any]:
        """
        Get the JSON response data.
        """
        return self.response.json()


class ResponseText(Question):
    """
    Question to get the response text.
    """
    
    def __init__(self, response: requests.Response):
        self.response = response
    
    def answered_by(self, actor: Actor) -> str:
        """
        Get the response text.
        """
        return self.response.text


class ResponseTime(Question):
    """
    Question to get the response time.
    """
    
    def __init__(self, response: requests.Response):
        self.response = response
    
    def answered_by(self, actor: Actor) -> float:
        """
        Get the response time in seconds.
        """
        return self.response.elapsed.total_seconds()


class JsonFieldValue(Question):
    """
    Question to get a specific field value from JSON response.
    """
    
    def __init__(self, response: requests.Response, field_path: str):
        self.response = response
        self.field_path = field_path
    
    def answered_by(self, actor: Actor) -> Any:
        """
        Get the field value from JSON response.
        """
        json_data = self.response.json()
        return self._get_nested_value(json_data, self.field_path)
    
    def _get_nested_value(self, data: Dict[str, Any], path: str) -> Any:
        """
        Get nested value from dictionary using dot notation.
        
        Args:
            data: Dictionary to search in
            path: Dot-separated path to the value
            
        Returns:
            The value at the specified path
        """
        keys = path.split('.')
        current = data
        
        for key in keys:
            if isinstance(current, dict) and key in current:
                current = current[key]
            else:
                return None
        
        return current


class HeaderValue(Question):
    """
    Question to get a specific header value.
    """
    
    def __init__(self, response: requests.Response, header_name: str):
        self.response = response
        self.header_name = header_name
    
    def answered_by(self, actor: Actor) -> Optional[str]:
        """
        Get the header value.
        """
        return self.response.headers.get(self.header_name)


class ResponseSize(Question):
    """
    Question to get the response size in bytes.
    """
    
    def __init__(self, response: requests.Response):
        self.response = response
    
    def answered_by(self, actor: Actor) -> int:
        """
        Get the response size in bytes.
        """
        return len(self.response.content)


class IsSuccessful(Question):
    """
    Question to check if the response was successful.
    """
    
    def __init__(self, response: requests.Response):
        self.response = response
    
    def answered_by(self, actor: Actor) -> bool:
        """
        Check if the response was successful.
        """
        return self.response.ok


class HasField(Question):
    """
    Question to check if JSON response has a specific field.
    """
    
    def __init__(self, response: requests.Response, field_path: str):
        self.response = response
        self.field_path = field_path
    
    def answered_by(self, actor: Actor) -> bool:
        """
        Check if the JSON response has the field.
        """
        try:
            json_data = self.response.json()
            keys = self.field_path.split('.')
            current = json_data
            
            for key in keys:
                if isinstance(current, dict) and key in current:
                    current = current[key]
                else:
                    return False
            
            return True
        except:
            return False