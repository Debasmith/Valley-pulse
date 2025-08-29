from apscheduler.schedulers.blocking import BlockingScheduler
import main

scheduler = BlockingScheduler()

# Run daily at 9 AM
scheduler.add_job(main.main, 'cron', hour=9, minute=0)
scheduler.start()