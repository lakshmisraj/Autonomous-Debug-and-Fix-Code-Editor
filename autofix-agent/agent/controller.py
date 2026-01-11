from agent.state import DebugState
from agent.tools import run_tests, read_file, write_file
from agent.agent import propose_fix

TARGET_FILE = "sample_project/calculator.py"

def run_agent():
    state = DebugState()

    while state.attempts < state.max_attempts:
        state.test_output = run_tests()

        if "FAILED" not in state.test_output:
            state.done = True
            state.summary = "All tests passing"
            return state

        file_content = read_file(TARGET_FILE)
        fix = propose_fix(state.test_output, file_content)

        write_file(fix["file"], fix["content"])
        state.attempts += 1

    state.summary = "Agent stopped after max attempts"
    return state