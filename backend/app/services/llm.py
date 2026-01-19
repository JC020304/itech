import requests
import json
from typing import List, Dict, Any
from app.core.config import settings

class MinimaxService:
    def __init__(self):
        self.api_key = settings.MINIMAX_API_KEY
        self.group_id = settings.MINIMAX_GROUP_ID
        self.base_url = "https://api.minimax.chat/v1/text/chatcompletion_pro" 

    def analyze_claim(self, query: str, context_chunks: List[str]) -> Dict[str, Any]:
        """
        Sends query + contract context to Minimax to judge claim eligibility.
        """
        
        # Construct the context string
        context_str = "\n\n".join([f"Contract Excerpt {i+1}:\n{chunk}" for i, chunk in enumerate(context_chunks)])
        
        system_prompt = """
        You are an expert insurance claim assistant.
        Your goal is to analyze the user's accident description against the provided contract clauses.
        
        REQUIRED INFORMATION FROM USER:
        1. Visit Date (Must match medical record time).
        2. Hospital Full Name.
        3. Personal Account Payment Amount.
        
        RULES:
        1. Analyze eligibility for EACH contract provided in the context.
        2. If multiple contracts apply, check for mutual exclusion (e.g., "cannot claim if paid by other commercial insurance").
        3. If mutually exclusive, recommend the one with the HIGHEST payout.
        4. If the user provided information is missing the REQUIRED fields, list them in 'missing_info'.
        
        OUTPUT FORMAT (JSON ONLY):
        {
          "is_claim_consultation": boolean,
          "missing_info": ["Hospital", "Date", "Payment Amount"], // List missing fields
          "contracts_analysis": [
             {
               "contract_name": "Inferred Name",
               "eligible": boolean,
               "reason": "Why eligible or not",
               "estimated_amount": "Amount or calculation method",
               "notes": "Mutual exclusion warnings etc."
             }
          ],
          "final_recommendation": "A friendly summary text for the user."
        }
        """
        
        user_message = f"""
        User Query: {query}
        
        Contract Context:
        {context_str}
        """
        
        payload = {
            "model": "abab5.5-chat", # Example model, can be updated
            "tokens_to_generate": 2048,
            "messages": [
                {"sender_type": "USER", "sender_name": "System", "text": system_prompt},
                {"sender_type": "USER", "sender_name": "User", "text": user_message}
            ],
            "bot_setting": {
                "bot_name": "Insurance Assistant",
                "content": "You are a helpful insurance assistant."
            },
            "reply_constraints": {"sender_type": "BOT", "sender_name": "Assistant"},
            "stream": False
        }
        
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}"
        }
        
        # Mock Response if no API Key (Development Mode)
        if not self.api_key:
            return self._mock_response(query)

        try:
            response = requests.post(self.base_url + f"?GroupId={self.group_id}", headers=headers, json=payload)
            response.raise_for_status()
            res_json = response.json()
            content = res_json['reply'] # Adjust based on actual Minimax response structure
            
            # Try to parse JSON from the text
            # LLMs sometimes wrap JSON in markdown blocks
            clean_content = content.replace("```json", "").replace("```", "").strip()
            return json.loads(clean_content)
        except Exception as e:
            print(f"LLM Error: {e}")
            return self._mock_response(query, error=str(e))

    def _mock_response(self, query: str, error: str = None) -> Dict[str, Any]:
        """
        Returns a structured mock response for testing frontend without burning tokens.
        """
        is_missing_info = "hospital" not in query.lower() and "amount" not in query.lower()
        
        return {
            "is_claim_consultation": True,
            "missing_info": ["Hospital Name", "Payment Amount"] if is_missing_info else [],
            "contracts_analysis": [
                {
                    "contract_name": "Mock Accident Insurance A",
                    "eligible": True,
                    "reason": "Accident matches coverage.",
                    "estimated_amount": "1000 RMB",
                    "notes": "Covers 80% of personal payment."
                }
            ],
            "final_recommendation": f"Mock Analysis: {error if error else 'Please provide missing info.'}"
        }

llm_service = MinimaxService()
