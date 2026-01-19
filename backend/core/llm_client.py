"""
Simple LLM client wrapper for OpenAI API calls.
"""
import json
from typing import List, Dict, Any, Optional
from openai import OpenAI


class LLMClient:
    """Wrapper around OpenAI API with simple interface for agent calls."""
    
    def __init__(self, api_key: str, model_name: str = "gpt-4o-mini"):
        """
        Initialize LLM client.
        
        Args:
            api_key: OpenAI API key
            model_name: Model to use (default: gpt-4o-mini)
        """
        if not api_key:
            raise ValueError("OPENAI_API_KEY must be provided")
        
        self.client = OpenAI(api_key=api_key)
        self.model_name = model_name
    
    async def chat_completion(
        self,
        system_prompt: str,
        user_messages: List[str],
        temperature: float = 0.5,
        max_tokens: Optional[int] = None,
        response_format: Optional[Dict[str, str]] = None
    ) -> str:
        """
        Make a chat completion request.
        
        Args:
            system_prompt: System message
            user_messages: List of user messages (will be combined)
            temperature: Temperature for generation (0.4-0.6 for deterministic)
            max_tokens: Optional max tokens
            response_format: Optional response format (e.g., {"type": "json_object"})
            
        Returns:
            Generated text response
        """
        messages = [{"role": "system", "content": system_prompt}]
        
        # Combine user messages into a single message if multiple provided
        combined_user_message = "\n\n".join(user_messages)
        messages.append({"role": "user", "content": combined_user_message})
        
        params = {
            "model": self.model_name,
            "messages": messages,
            "temperature": temperature,
        }
        
        if max_tokens:
            params["max_tokens"] = max_tokens
        
        if response_format:
            params["response_format"] = response_format
        
        try:
            response = self.client.chat.completions.create(**params)
            return response.choices[0].message.content
        except Exception as e:
            raise Exception(f"LLM API call failed: {str(e)}")
    
    async def chat_completion_json(
        self,
        system_prompt: str,
        user_messages: List[str],
        temperature: float = 0.5,
        max_tokens: Optional[int] = None
    ) -> Dict[str, Any]:
        """Make a chat completion request expecting JSON response."""
        response = await self.chat_completion(
            system_prompt=system_prompt,
            user_messages=user_messages,
            temperature=temperature,
            max_tokens=max_tokens,
            response_format={"type": "json_object"}
        )
        try:
            return json.loads(response)
        except json.JSONDecodeError as e:
            raise Exception(f"Failed to parse JSON response: {str(e)}")
