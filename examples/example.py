def agent(goal):
    plan=goal.split(";")
    return [step.strip() for step in plan if step.strip()]
print(agent("research; draft; verify"))
