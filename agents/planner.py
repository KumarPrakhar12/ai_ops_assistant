from llm.llm_client import query_llm
import json

class PlannerAgent:
    @staticmethod
    def create_plan(user_input):
        """
        Converts natural language task into a JSON plan of steps.
        """
        prompt = f"""
        Convert the user request into a JSON plan with steps.
        Each step must include:
        - tool: the tool to use (WeatherTool, GitHubTool)
        - action: method to call
        - params: parameters as a dictionary

        User request: "{user_input}"

        Output only valid JSON.
        """
        response = query_llm(prompt)
        try:
            return json.loads(response)
        except:
            return {"steps": []}
