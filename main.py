from agents.planner import PlannerAgent
from agents.executor import ExecutorAgent
from agents.verifier import VerifierAgent

def run_task(user_input):
    # Since all methods are static, you don’t need to instantiate
    plan = PlannerAgent.create_plan(user_input)
    execution_results = ExecutorAgent.execute_plan(plan)
    final_output = VerifierAgent.verify(execution_results)
    return final_output

if __name__ == "__main__":
    print("=== AI Operations Assistant ===")
    user_input = input("Enter your task: ")   # <-- now this will show
    output = run_task(user_input)
    print("\n=== Final Output ===")
    print(output)
