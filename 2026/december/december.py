from datetime import datetime
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)


def log_reporting_period(target_date: datetime | None = None) -> None:
    """Log the active reporting month dynamically or for a specified date."""
    report_date = target_date or datetime.now()
    month_label = report_date.strftime("%B %Y")
    logger.info("Initialized process for reporting period: %s", month_label)


if __name__ == "__main__":
    # Defaults to the current month, or pass a specific date (e.g., datetime(2026, 12, 1))
    log_reporting_period()
