"""
Campaign Scheduler Service
Handles automated scheduling of outreach campaigns and follow-ups
"""
import os
import logging
from datetime import datetime, timedelta
from typing import Optional, List, Dict, Callable
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from apscheduler.triggers.interval import IntervalTrigger
from apscheduler.triggers.date import DateTrigger
import threading

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class CampaignScheduler:
    """Scheduler for automated outreach campaigns"""

    def __init__(self):
        self.scheduler = BackgroundScheduler()
        self.jobs = {}
        self._lock = threading.Lock()
        self.is_running = False

    def start(self):
        """Start the scheduler"""
        if not self.is_running:
            self.scheduler.start()
            self.is_running = True
            logger.info("Campaign scheduler started")

    def stop(self):
        """Stop the scheduler"""
        if self.is_running:
            self.scheduler.shutdown()
            self.is_running = False
            logger.info("Campaign scheduler stopped")

    def add_email_campaign(
        self,
        campaign_id: str,
        send_function: Callable,
        schedule_type: str = 'daily',
        hour: int = 9,
        minute: int = 0,
        timezone: str = 'US/Central',
        max_per_day: int = 50,
        days_of_week: str = 'mon-fri'
    ) -> str:
        """
        Add an email campaign to the scheduler

        Args:
            campaign_id: Unique identifier for this campaign
            send_function: Function to call that sends the emails
            schedule_type: 'daily', 'weekly', or 'interval'
            hour: Hour to run (0-23)
            minute: Minute to run (0-59)
            timezone: Timezone for scheduling
            max_per_day: Maximum emails to send per execution
            days_of_week: Days to run ('mon-fri', 'mon-sun', etc.)
        """
        job_id = f"campaign_{campaign_id}"

        with self._lock:
            # Remove existing job if present
            if job_id in self.jobs:
                self.scheduler.remove_job(job_id)

            if schedule_type == 'daily':
                trigger = CronTrigger(
                    hour=hour,
                    minute=minute,
                    day_of_week=days_of_week,
                    timezone=timezone
                )
            elif schedule_type == 'weekly':
                trigger = CronTrigger(
                    hour=hour,
                    minute=minute,
                    day_of_week='mon',
                    timezone=timezone
                )
            elif schedule_type == 'interval':
                trigger = IntervalTrigger(hours=24)
            else:
                raise ValueError(f"Unknown schedule type: {schedule_type}")

            job = self.scheduler.add_job(
                send_function,
                trigger=trigger,
                id=job_id,
                kwargs={'max_emails': max_per_day},
                replace_existing=True
            )

            self.jobs[job_id] = {
                'campaign_id': campaign_id,
                'schedule_type': schedule_type,
                'hour': hour,
                'minute': minute,
                'timezone': timezone,
                'max_per_day': max_per_day,
                'created_at': datetime.utcnow().isoformat()
            }

            logger.info(f"Added email campaign job: {job_id}")
            return job_id

    def add_follow_up_job(
        self,
        contact_id: int,
        send_function: Callable,
        follow_up_date: datetime,
        follow_up_number: int = 1
    ) -> str:
        """
        Schedule a follow-up email for a specific contact

        Args:
            contact_id: Database ID of the contact
            send_function: Function to send the follow-up
            follow_up_date: When to send the follow-up
            follow_up_number: Which follow-up this is (1, 2, 3, etc.)
        """
        job_id = f"followup_{contact_id}_{follow_up_number}"

        with self._lock:
            # Remove existing job if present
            if job_id in self.jobs:
                self.scheduler.remove_job(job_id)

            trigger = DateTrigger(run_date=follow_up_date)

            job = self.scheduler.add_job(
                send_function,
                trigger=trigger,
                id=job_id,
                kwargs={
                    'contact_id': contact_id,
                    'follow_up_number': follow_up_number
                },
                replace_existing=True
            )

            self.jobs[job_id] = {
                'contact_id': contact_id,
                'follow_up_number': follow_up_number,
                'scheduled_for': follow_up_date.isoformat(),
                'created_at': datetime.utcnow().isoformat()
            }

            logger.info(f"Scheduled follow-up {follow_up_number} for contact {contact_id} at {follow_up_date}")
            return job_id

    def schedule_forum_post(
        self,
        post_id: str,
        post_function: Callable,
        post_date: datetime,
        platform: str
    ) -> str:
        """
        Schedule a forum post

        Args:
            post_id: Unique identifier for this post
            post_function: Function to execute the post
            post_date: When to post
            platform: Platform name (reddit, linkedin, etc.)
        """
        job_id = f"post_{platform}_{post_id}"

        with self._lock:
            trigger = DateTrigger(run_date=post_date)

            job = self.scheduler.add_job(
                post_function,
                trigger=trigger,
                id=job_id,
                replace_existing=True
            )

            self.jobs[job_id] = {
                'post_id': post_id,
                'platform': platform,
                'scheduled_for': post_date.isoformat(),
                'created_at': datetime.utcnow().isoformat()
            }

            logger.info(f"Scheduled {platform} post for {post_date}")
            return job_id

    def add_analytics_job(
        self,
        analytics_function: Callable,
        hour: int = 23,
        minute: int = 59
    ) -> str:
        """Add daily analytics snapshot job"""
        job_id = "daily_analytics"

        with self._lock:
            trigger = CronTrigger(hour=hour, minute=minute)

            job = self.scheduler.add_job(
                analytics_function,
                trigger=trigger,
                id=job_id,
                replace_existing=True
            )

            self.jobs[job_id] = {
                'type': 'analytics',
                'schedule': f'{hour}:{minute} daily',
                'created_at': datetime.utcnow().isoformat()
            }

            logger.info("Added daily analytics job")
            return job_id

    def remove_job(self, job_id: str) -> bool:
        """Remove a scheduled job"""
        with self._lock:
            try:
                self.scheduler.remove_job(job_id)
                if job_id in self.jobs:
                    del self.jobs[job_id]
                logger.info(f"Removed job: {job_id}")
                return True
            except Exception as e:
                logger.error(f"Failed to remove job {job_id}: {e}")
                return False

    def get_jobs(self) -> List[Dict]:
        """Get list of all scheduled jobs"""
        jobs_list = []
        for job in self.scheduler.get_jobs():
            job_info = self.jobs.get(job.id, {})
            jobs_list.append({
                'id': job.id,
                'next_run': job.next_run_time.isoformat() if job.next_run_time else None,
                **job_info
            })
        return jobs_list

    def get_job_status(self, job_id: str) -> Optional[Dict]:
        """Get status of a specific job"""
        job = self.scheduler.get_job(job_id)
        if job:
            return {
                'id': job.id,
                'next_run': job.next_run_time.isoformat() if job.next_run_time else None,
                **self.jobs.get(job_id, {})
            }
        return None

    def pause_job(self, job_id: str) -> bool:
        """Pause a scheduled job"""
        try:
            self.scheduler.pause_job(job_id)
            logger.info(f"Paused job: {job_id}")
            return True
        except Exception as e:
            logger.error(f"Failed to pause job {job_id}: {e}")
            return False

    def resume_job(self, job_id: str) -> bool:
        """Resume a paused job"""
        try:
            self.scheduler.resume_job(job_id)
            logger.info(f"Resumed job: {job_id}")
            return True
        except Exception as e:
            logger.error(f"Failed to resume job {job_id}: {e}")
            return False


class FollowUpManager:
    """Manages automated follow-up sequences"""

    def __init__(self, scheduler: CampaignScheduler, email_service, db_session):
        self.scheduler = scheduler
        self.email_service = email_service
        self.db = db_session
        self.follow_up_intervals = [7, 14, 21]  # Days between follow-ups

    def schedule_follow_ups(
        self,
        contact_id: int,
        initial_sent_date: datetime,
        max_follow_ups: int = 3
    ):
        """
        Schedule follow-up emails for a contact

        Args:
            contact_id: Contact database ID
            initial_sent_date: When the initial email was sent
            max_follow_ups: Maximum number of follow-ups
        """
        for i, days in enumerate(self.follow_up_intervals[:max_follow_ups], 1):
            follow_up_date = initial_sent_date + timedelta(days=days)

            # Don't schedule if date is in the past
            if follow_up_date > datetime.utcnow():
                self.scheduler.add_follow_up_job(
                    contact_id=contact_id,
                    send_function=self._send_follow_up,
                    follow_up_date=follow_up_date,
                    follow_up_number=i
                )

    def _send_follow_up(self, contact_id: int, follow_up_number: int):
        """Send a follow-up email"""
        from ..models import Contact, OutreachLog, Template, OutreachStatus

        contact = self.db.query(Contact).get(contact_id)
        if not contact:
            logger.error(f"Contact {contact_id} not found")
            return

        # Check if contact has already responded
        recent_reply = self.db.query(OutreachLog).filter(
            OutreachLog.contact_id == contact_id,
            OutreachLog.status == OutreachStatus.REPLIED.value
        ).first()

        if recent_reply:
            logger.info(f"Contact {contact_id} already replied, skipping follow-up")
            return

        # Get follow-up template
        template = self.db.query(Template).filter(
            Template.is_follow_up == True,
            Template.follow_up_sequence == follow_up_number,
            Template.channel == 'email'
        ).first()

        if not template:
            logger.error(f"No follow-up template found for sequence {follow_up_number}")
            return

        # Send the follow-up
        # Implementation would call email_service here
        logger.info(f"Sending follow-up {follow_up_number} to contact {contact_id}")

    def cancel_follow_ups(self, contact_id: int):
        """Cancel all pending follow-ups for a contact"""
        for i in range(1, 4):
            job_id = f"followup_{contact_id}_{i}"
            self.scheduler.remove_job(job_id)


# Global scheduler instance
_scheduler = None


def get_scheduler() -> CampaignScheduler:
    """Get or create the global scheduler instance"""
    global _scheduler
    if _scheduler is None:
        _scheduler = CampaignScheduler()
    return _scheduler
