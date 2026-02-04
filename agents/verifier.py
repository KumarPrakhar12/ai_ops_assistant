from llm.llm_client import query_llm
import json

class VerifierAgent:
    @staticmethod
    def verify(results):
        """
        Uses LLM to validate and correct the results.
        """
        prompt = f"""
        Validate and correct the following results if needed.
        Ensure JSON format and all required fields are present.

        Results: {results}
        """
        response = query_llm(prompt)
        try:
            return json.loads(response)
        except:
            return results
