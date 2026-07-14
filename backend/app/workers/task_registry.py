from app.core.constants import (
    JOB_TYPE_EMAIL_SIMULATION,
    JOB_TYPE_REPORT_GENERATION,
    JOB_TYPE_FILE_PROCESSING,
    JOB_TYPE_DATA_TRANSFORMATION,
)
from app.workers.task_handlers import (
    process_email_simulation,
    process_report_generation,
    process_file_processing,
    process_data_transformation,
)


TASK_HANDLER_MAP = {
    JOB_TYPE_EMAIL_SIMULATION: process_email_simulation,
    JOB_TYPE_REPORT_GENERATION: process_report_generation,
    JOB_TYPE_FILE_PROCESSING: process_file_processing,
    JOB_TYPE_DATA_TRANSFORMATION: process_data_transformation,
}