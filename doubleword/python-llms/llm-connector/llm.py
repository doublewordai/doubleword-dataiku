# This file is the implementation of custom LLM llm-connector
from dataiku.llm.python import BaseLLM
from openai import OpenAI
import json
import logging 
import requests

logger = logging.getLogger(__name__)

class MyLLM(BaseLLM):
    def __init__(self):
        pass
  

    def set_config(self, config: dict, plugin_config: dict) -> None:
        self.config = config
        self.access_token = config.get("oauth").get("snowflake_oauth")
        self.model = config.get("model", None)
        self.base_url = config.get("endpoint_url")
        self.account_url = config.get("account_url")

    def process(self, query, settings, trace):
        prompt = query["messages"][-1]["content"]
        
       # Prepare the token request body
        token_request_body = {
                "AUTHENTICATOR": "OAUTH",
                "TOKEN": self.access_token
            }
        tr_data = {"data": token_request_body}

        # Make the POST request to Snowflake
        snow_response = requests.post(
                f"{self.account_url}/session/v1/login-request",
                json=tr_data
            )
        
        snow_response.raise_for_status()  # Raise an exception for HTTP errors

        # Extract the session token
        token_resp = snow_response.json()
        logger.info("token", token_resp)
        session_str = token_resp["data"]["token"]
        token = f'Snowflake Token="{session_str}"'
 
        
       # token = f'\"{token_extract}\"'
        headers = {
            'Authorization': token
            }
        print("PROMPT")
        print(prompt)
        payload = {
            "model": self.model,
            "messages": [{"role" : "user", "content": prompt}]
    }

   
        # Validate the connection.
        response = requests.post(f'{self.base_url}/v1/chat/completions', headers=headers, json=payload)
        response_data = json.loads(response.text)
        print("response", response_data)
        
        return {
           "text": response_data["choices"][0]["message"]["content"],
           "promptTokens": response_data["usage"]["prompt_tokens"],
           "completionTokens": response_data["usage"]["completion_tokens"],
           "estimatedCost": None,
           "toolCalls": response_data["choices"][0]["message"].get("tool_calls",[]),
         }
    
