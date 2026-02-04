from tools.weather_tool import WeatherTool
from tools.github_tool import GitHubTool

class ExecutorAgent:
    TOOL_MAP = {
        "WeatherTool": WeatherTool,
        "GitHubTool": GitHubTool
    }

    @staticmethod
    def execute_plan(plan):
        """
        Executes each step from the plan using the appropriate tool.
        """
        results = []
        for step in plan.get("steps", []):
            tool = ExecutorAgent.TOOL_MAP.get(step["tool"])
            action = getattr(tool, step["action"])
            res = action(**step["params"])
            results.append({step["tool"]: res})
        return results
