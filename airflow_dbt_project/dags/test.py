from databricks.sdk import WorkspaceClient

ws = WorkspaceClient(
    host=" ",
    token=" "

)


job_trigger = ws.jobs.run_now(job_id= )

# print(job_trigger)

while True:
    job_status = ws.jobs.get_run(run_id=job_trigger.run_id)
    state = job_status.state.life_cycle_state
    if state in ["TERMINATED", "SKIPPED", "INTERNAL_ERROR"]:
        print(f"Job finished with state: {state}")
        break
    else:
        print(f"Job is still running. Current state: {state}")

    time.sleep(5)  # Wait for 10 seconds before checking again    