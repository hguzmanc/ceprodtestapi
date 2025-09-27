"""
API automation tasks for Screenplay pattern.
"""
from ..tasks.task import Task
from ..actors.actor import Actor
from ..abilities.make_api_requests import MakeApiRequests
from typing import Optional, Dict, Any, Union
import requests


class MakeGetRequest(Task):
    """
    Task to make a GET request.
    """
    
    def __init__(self, endpoint: str, params: Optional[Dict[str, Any]] = None,
                 headers: Optional[Dict[str, str]] = None):
        self.endpoint = endpoint
        self.params = params
        self.headers = headers
    
    def perform_as(self, actor: Actor) -> requests.Response:
        """
        Make a GET request.
        """
        api_ability = actor.get_ability(MakeApiRequests)
        return api_ability.get(self.endpoint, self.params, self.headers)


class MakePostRequest(Task):
    """
    Task to make a POST request.
    """
    
    def __init__(self, endpoint: str, data: Optional[Union[Dict, str]] = None,
                 json_data: Optional[Dict[str, Any]] = None,
                 headers: Optional[Dict[str, str]] = None):
        self.endpoint = endpoint
        self.data = data
        self.json_data = json_data
        self.headers = headers
    
    def perform_as(self, actor: Actor) -> requests.Response:
        """
        Make a POST request.
        """
        api_ability = actor.get_ability(MakeApiRequests)
        return api_ability.post(self.endpoint, self.data, self.json_data, self.headers)


class MakePutRequest(Task):
    """
    Task to make a PUT request.
    """
    
    def __init__(self, endpoint: str, data: Optional[Union[Dict, str]] = None,
                 json_data: Optional[Dict[str, Any]] = None,
                 headers: Optional[Dict[str, str]] = None):
        self.endpoint = endpoint
        self.data = data
        self.json_data = json_data
        self.headers = headers
    
    def perform_as(self, actor: Actor) -> requests.Response:
        """
        Make a PUT request.
        """
        api_ability = actor.get_ability(MakeApiRequests)
        return api_ability.put(self.endpoint, self.data, self.json_data, self.headers)


class MakeDeleteRequest(Task):
    """
    Task to make a DELETE request.
    """
    
    def __init__(self, endpoint: str, headers: Optional[Dict[str, str]] = None):
        self.endpoint = endpoint
        self.headers = headers
    
    def perform_as(self, actor: Actor) -> requests.Response:
        """
        Make a DELETE request.
        """
        api_ability = actor.get_ability(MakeApiRequests)
        return api_ability.delete(self.endpoint, self.headers)


class SetApiAuth(Task):
    """
    Task to set API authentication.
    """
    
    def __init__(self, auth_type: str, **kwargs):
        self.auth_type = auth_type
        self.kwargs = kwargs
    
    def perform_as(self, actor: Actor) -> Any:
        """
        Set API authentication.
        """
        api_ability = actor.get_ability(MakeApiRequests)
        return api_ability.set_auth(self.auth_type, **self.kwargs)


class SetApiBaseUrl(Task):
    """
    Task to set API base URL.
    """
    
    def __init__(self, base_url: str):
        self.base_url = base_url
    
    def perform_as(self, actor: Actor) -> Any:
        """
        Set API base URL.
        """
        api_ability = actor.get_ability(MakeApiRequests)
        return api_ability.set_base_url(self.base_url)