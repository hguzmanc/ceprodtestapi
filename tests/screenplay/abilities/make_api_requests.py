"""
Make API Requests ability for Screenplay pattern.
Allows an actor to make HTTP requests to APIs.
"""
import requests
import json
from typing import Dict, Any, Optional, Union
from .ability import Ability


class MakeApiRequests(Ability):
    """
    Ability to make HTTP requests to APIs.
    """
    
    def __init__(self, base_url: str = "", timeout: int = 30, headers: Optional[Dict[str, str]] = None):
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout
        self.default_headers = headers or {}
        self.session = requests.Session()
        self.session.headers.update(self.default_headers)
    
    def perform(self, actor, *args, **kwargs) -> Any:
        """
        Perform the ability.
        """
        return self
    
    def get(self, endpoint: str, params: Optional[Dict[str, Any]] = None, 
            headers: Optional[Dict[str, str]] = None) -> requests.Response:
        """
        Make a GET request.
        
        Args:
            endpoint: API endpoint
            params: Query parameters
            headers: Request headers
            
        Returns:
            Response object
        """
        url = self._build_url(endpoint)
        request_headers = self._merge_headers(headers)
        
        response = self.session.get(
            url, 
            params=params, 
            headers=request_headers, 
            timeout=self.timeout
        )
        return response
    
    def post(self, endpoint: str, data: Optional[Union[Dict, str]] = None,
             json_data: Optional[Dict[str, Any]] = None, 
             headers: Optional[Dict[str, str]] = None) -> requests.Response:
        """
        Make a POST request.
        
        Args:
            endpoint: API endpoint
            data: Request data
            json_data: JSON data
            headers: Request headers
            
        Returns:
            Response object
        """
        url = self._build_url(endpoint)
        request_headers = self._merge_headers(headers)
        
        response = self.session.post(
            url,
            data=data,
            json=json_data,
            headers=request_headers,
            timeout=self.timeout
        )
        return response
    
    def put(self, endpoint: str, data: Optional[Union[Dict, str]] = None,
            json_data: Optional[Dict[str, Any]] = None,
            headers: Optional[Dict[str, str]] = None) -> requests.Response:
        """
        Make a PUT request.
        
        Args:
            endpoint: API endpoint
            data: Request data
            json_data: JSON data
            headers: Request headers
            
        Returns:
            Response object
        """
        url = self._build_url(endpoint)
        request_headers = self._merge_headers(headers)
        
        response = self.session.put(
            url,
            data=data,
            json=json_data,
            headers=request_headers,
            timeout=self.timeout
        )
        return response
    
    def delete(self, endpoint: str, headers: Optional[Dict[str, str]] = None) -> requests.Response:
        """
        Make a DELETE request.
        
        Args:
            endpoint: API endpoint
            headers: Request headers
            
        Returns:
            Response object
        """
        url = self._build_url(endpoint)
        request_headers = self._merge_headers(headers)
        
        response = self.session.delete(
            url,
            headers=request_headers,
            timeout=self.timeout
        )
        return response
    
    def _build_url(self, endpoint: str) -> str:
        """
        Build the full URL.
        
        Args:
            endpoint: API endpoint
            
        Returns:
            Full URL
        """
        if endpoint.startswith('http'):
            return endpoint
        return f"{self.base_url}/{endpoint.lstrip('/')}"
    
    def _merge_headers(self, headers: Optional[Dict[str, str]]) -> Dict[str, str]:
        """
        Merge request headers with default headers.
        
        Args:
            headers: Request headers
            
        Returns:
            Merged headers
        """
        if headers is None:
            return self.default_headers.copy()
        
        merged_headers = self.default_headers.copy()
        merged_headers.update(headers)
        return merged_headers
    
    def set_auth(self, auth_type: str, **kwargs) -> 'MakeApiRequests':
        """
        Set authentication.
        
        Args:
            auth_type: Type of authentication ('basic', 'bearer', 'api_key')
            **kwargs: Authentication parameters
        """
        if auth_type == 'basic':
            self.session.auth = (kwargs.get('username'), kwargs.get('password'))
        elif auth_type == 'bearer':
            self.session.headers['Authorization'] = f"Bearer {kwargs.get('token')}"
        elif auth_type == 'api_key':
            self.session.headers[kwargs.get('header_name', 'X-API-Key')] = kwargs.get('api_key')
        
        return self
    
    def set_base_url(self, base_url: str) -> 'MakeApiRequests':
        """
        Set the base URL.
        
        Args:
            base_url: Base URL for API requests
        """
        self.base_url = base_url.rstrip('/')
        return self
    
    def set_timeout(self, timeout: int) -> 'MakeApiRequests':
        """
        Set the request timeout.
        
        Args:
            timeout: Timeout in seconds
        """
        self.timeout = timeout
        return self
    
    def add_header(self, key: str, value: str) -> 'MakeApiRequests':
        """
        Add a default header.
        
        Args:
            key: Header key
            value: Header value
        """
        self.session.headers[key] = value
        return self
    
    def remove_header(self, key: str) -> 'MakeApiRequests':
        """
        Remove a default header.
        
        Args:
            key: Header key to remove
        """
        if key in self.session.headers:
            del self.session.headers[key]
        return self