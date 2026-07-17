from airflow.sdk import  dag, task
from airflow.operators.bash import BashOperator
from databricks.sdk import WorkspaceClient
from databricks.sdk.service.jobs import RunLifeCycleState,RunResultState

import time 


@dag 
def orchestrate():

    @task
    def ingest_cdc():

        ws = WorkspaceClient(
            host="",
            token=""

        )


        job_trigger = ws.jobs.run_now(job_id=879877213064883)

        # print(job_trigger)

        while True:
            job_status = ws.jobs.get_run(run_id=job_trigger.run_id)
            state = job_status.state.life_cycle_state
            if state in [ RunLifeCycleState.TERMINATED,  RunLifeCycleState.SKIPPED, RunLifeCycleState.INTERNAL_ERROR]:
                print(f"Job finished with state: {state}")
                break
            else:
                print(f"Job is still running. Current state: {state}")

            time.sleep(5)  # Wait for 10 seconds before checking again    

        return "CDC Ingested"

    
    @task.bash
    def source_freshness():
        return "cd /opt/airflow/walmart_project && dbt source freshness"
    


    silver_technical = BashOperator(
        task_id = 'silver_technical',
        bash_command='cd /opt/airflow/walmart_project && dbt run --select silver_t'
    )
    
    silver_technical_tests = BashOperator(
        task_id = 'silver_technical_tests',
        bash_command='cd /opt/airflow/walmart_project && dbt test --select silver_t'
    )


    silver_business = BashOperator(
        task_id = 'silver_business',
        bash_command='cd /opt/airflow/walmart_project && dbt run  --select silver_b'
    )

    silver_business_tests = BashOperator(
        task_id = 'silver_business_tests',
        bash_command='cd /opt/airflow/walmart_project && dbt test  --select silver_b'
    )

    gold_ephemeral =  BashOperator(
        task_id='gold_epemeral',
        bash_command='cd /opt/airflow/walmart_project && dbt run  --select gold/epehemeral'

    )

    gold_dimensions =  BashOperator(
        task_id='gold_dimensions',
        bash_command='cd /opt/airflow/walmart_project && dbt snapshot'
    )

    gold_facts = BashOperator(
        task_id='gold_facts',
        bash_command='cd /opt/airflow/walmart_project && dbt run  --select gold/fact'

    )

    ingest_cdc() >> source_freshness() >> silver_technical >> silver_technical_tests >> silver_business >> silver_business_tests >>gold_ephemeral >> gold_dimensions >> gold_facts

orchestrate_dag = orchestrate()