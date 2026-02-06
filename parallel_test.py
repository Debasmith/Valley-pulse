import asyncio
from parallel import AsyncParallel

# Initialize the Parallel client


# Execute the task run and await the result
run_result = asyncio.run(
    client.task_run.execute(
        input="United Nations",
        output="The founding date of the company in the format MM-YYYY",
        processor="base"
    )
)
print(run_result)