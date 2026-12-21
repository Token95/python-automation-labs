"""
Author: Devon Brown

Lab: Secure Database Automation with Python and SQLite

Purpose:
This script demonstrates how Python can securely automate database tasks.

The script will:
1. Create or connect to a SQLite database named security.db.
2. Create a logs table.
3. Insert sample security events.
4. Use a parameterized SELECT query to retrieve WARNING and ERROR events.
5. Use a parameterized UPDATE query to flag ERROR events.
6. Export the selected alerts to alerts.csv.
7. Record program activity and errors in run.log.
8. Use try/except/finally blocks for error handling.

The use of parameterized queries helps prevent SQL injection by keeping
SQL commands separate from the values supplied to those commands.
"""

# Import Python's built-in SQLite library.
# This allows the script to create and work with a local database.
import sqlite3

# Import the CSV library.
# This is used to export selected security alerts into alerts.csv.
import csv

# Import the logging library.
# This records successful actions and errors in run.log.
import logging

# Import Path from pathlib.
# Path makes it easier to create reliable file locations.
from pathlib import Path


# ------------------------------------------------------------
# FILE AND FOLDER SETTINGS
# ------------------------------------------------------------

# Identify the folder where this Python script is stored.
# The database, CSV report, and log file will be saved
# in the same folder as the script.
base_dir = Path(__file__).resolve().parent

# Set the path for the SQLite database.
database_file = base_dir / "security.db"

# Set the path for the CSV alert report.
csv_file = base_dir / "alerts.csv"

# Set the path for the program activity log.
log_file = base_dir / "run.log"


# ------------------------------------------------------------
# LOGGING CONFIGURATION
# ------------------------------------------------------------

# Configure Python logging.
#
# filename:
# Sends log messages to run.log.
#
# level=logging.INFO:
# Records normal program activity, warnings, and errors.
#
# format:
# Adds a timestamp, log level, and message to each entry.
logging.basicConfig(
    filename=log_file,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


# ------------------------------------------------------------
# DATABASE TABLE FUNCTION
# ------------------------------------------------------------

def create_logs_table(connection):
    """
    Create the logs table if it does not already exist.

    The table stores simulated security events.

    Fields:
    id:
        Unique number for each log entry.

    event_time:
        Date and time the event occurred.

    username:
        User or account connected to the event.

    severity:
        Event classification such as INFO, WARNING, or ERROR.

    message:
        Description of the security event.

    flagged:
        Indicates whether the event requires attention.
        A value of 1 means flagged.
        A value of 0 means not flagged.
    """

    # Create the SQL command used to build the logs table.
    #
    # IF NOT EXISTS prevents an error if the table
    # was already created during a previous run.
    create_table_query = """
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_time TEXT NOT NULL,
            username TEXT NOT NULL,
            severity TEXT NOT NULL,
            message TEXT NOT NULL,
            flagged INTEGER NOT NULL DEFAULT 0
        )
    """

    # Execute the CREATE TABLE command.
    connection.execute(create_table_query)

    # Commit the database transaction.
    # This saves the table structure to the database.
    connection.commit()

    # Record the successful action in run.log.
    logging.info("The logs table was created or verified successfully.")


# ------------------------------------------------------------
# SAMPLE DATA FUNCTION
# ------------------------------------------------------------

def insert_sample_logs(connection):
    """
    Insert sample security events into the logs table.

    The function first checks whether the table already contains
    records. This prevents duplicate sample data from being inserted
    every time the program runs.
    """

    # Count how many records currently exist in the logs table.
    count_query = "SELECT COUNT(*) FROM logs"

    # Execute the count query and retrieve the first value.
    row_count = connection.execute(count_query).fetchone()[0]

    # If the table already contains records, skip the insert.
    if row_count > 0:
        logging.info(
            "Sample data was not inserted because the logs table "
            "already contains records."
        )
        return

    # Create sample security log records.
    #
    # INFO represents normal activity.
    # WARNING represents suspicious activity.
    # ERROR represents a serious security or system problem.
    sample_logs = [
        (
            "2026-07-24 08:15:00",
            "dbrown",
            "INFO",
            "User successfully signed in."
        ),
        (
            "2026-07-24 08:20:16",
            "administrator",
            "WARNING",
            "Multiple failed login attempts detected."
        ),
        (
            "2026-07-24 08:22:40",
            "service_account",
            "ERROR",
            "Database authentication failed."
        ),
        (
            "2026-07-24 08:30:12",
            "dbrown",
            "WARNING",
            "Unauthorized file access attempt detected."
        ),
        (
            "2026-07-24 08:35:51",
            "administrator",
            "ERROR",
            "Firewall service stopped unexpectedly."
        ),
        (
            "2026-07-24 08:40:03",
            "system",
            "INFO",
            "Scheduled security scan completed."
        )
    ]

    # Create a parameterized INSERT statement.
    #
    # The question mark placeholders keep the SQL command
    # separate from the data being inserted.
    #
    # This is safer than building SQL statements with
    # string concatenation.
    insert_query = """
        INSERT INTO logs (
            event_time,
            username,
            severity,
            message
        )
        VALUES (?, ?, ?, ?)
    """

    # Insert all sample records into the table.
    connection.executemany(insert_query, sample_logs)

    # Save the inserted records.
    connection.commit()

    # Record the number of inserted records in run.log.
    logging.info(
        "%s sample security log records were inserted.",
        len(sample_logs)
    )


# ------------------------------------------------------------
# PARAMETERIZED UPDATE FUNCTION
# ------------------------------------------------------------

def flag_error_events(connection):
    """
    Flag all ERROR events by changing the flagged field to 1.

    This function uses a parameterized UPDATE query.
    Parameterized queries help protect the integrity of the database
    and reduce the risk of SQL injection.
    """

    # Create a parameterized UPDATE statement.
    #
    # The first placeholder receives the flag value.
    # The second placeholder receives the severity value.
    update_query = """
        UPDATE logs
        SET flagged = ?
        WHERE severity = ?
    """

    # Execute the UPDATE using values supplied separately.
    #
    # 1 means that the event is flagged.
    # ERROR identifies which events should be updated.
    cursor = connection.execute(
        update_query,
        (1, "ERROR")
    )

    # Save the database changes.
    connection.commit()

    # Record how many rows were updated.
    logging.info(
        "%s ERROR events were flagged.",
        cursor.rowcount
    )

    # Return the number of updated records.
    return cursor.rowcount


# ------------------------------------------------------------
# PARAMETERIZED SELECT FUNCTION
# ------------------------------------------------------------

def retrieve_alerts(connection, severities):
    """
    Retrieve WARNING and ERROR security events.

    The query uses placeholders instead of inserting the severity
    values directly into the SQL statement.

    This helps prevent SQL injection because supplied values are
    treated as data instead of executable SQL commands.
    """

    # Create a parameterized SELECT statement.
    #
    # The IN (?, ?) section allows two severity values
    # to be passed into the query securely.
    select_query = """
        SELECT
            id,
            event_time,
            username,
            severity,
            message,
            flagged
        FROM logs
        WHERE severity IN (?, ?)
        ORDER BY event_time DESC
    """

    # Execute the query using the severity values.
    cursor = connection.execute(
        select_query,
        severities
    )

    # Retrieve all matching records.
    alerts = cursor.fetchall()

    # Record how many records were retrieved.
    logging.info(
        "%s WARNING or ERROR records were retrieved.",
        len(alerts)
    )

    # Return the selected rows to the main function.
    return alerts


# ------------------------------------------------------------
# CSV EXPORT FUNCTION
# ------------------------------------------------------------

def export_alerts_to_csv(alerts):
    """
    Export WARNING and ERROR records into alerts.csv.

    The CSV report allows a security analyst to review the selected
    alerts without directly opening the SQLite database.
    """

    # Define the column names that will appear in the CSV report.
    fieldnames = [
        "ID",
        "Event Time",
        "Username",
        "Severity",
        "Message",
        "Flagged"
    ]

    # Open alerts.csv in write mode.
    #
    # newline="" prevents extra blank rows on Windows.
    # encoding="utf-8" supports a wide range of characters.
    with csv_file.open(
        mode="w",
        newline="",
        encoding="utf-8"
    ) as report:

        # Create a dictionary-based CSV writer.
        writer = csv.DictWriter(
            report,
            fieldnames=fieldnames
        )

        # Write the CSV column headers.
        writer.writeheader()

        # Loop through each selected database record.
        for alert in alerts:

            # Write one alert record to the CSV report.
            writer.writerow(
                {
                    "ID": alert["id"],
                    "Event Time": alert["event_time"],
                    "Username": alert["username"],
                    "Severity": alert["severity"],
                    "Message": alert["message"],
                    "Flagged": alert["flagged"]
                }
            )

    # Record the successful export in run.log.
    logging.info(
        "%s alert records were exported to %s.",
        len(alerts),
        csv_file
    )


# ------------------------------------------------------------
# TERMINAL DISPLAY FUNCTION
# ------------------------------------------------------------

def display_alerts(alerts):
    """
    Display selected alerts in the terminal.

    This provides immediate confirmation that the query
    returned the expected records.
    """

    print()
    print("Security Alerts")
    print("-" * 100)

    # Check whether any alerts were returned.
    if not alerts:
        print("No WARNING or ERROR events were found.")
        return

    # Display each alert in a readable format.
    for alert in alerts:
        print(
            f"ID: {alert['id']} | "
            f"Time: {alert['event_time']} | "
            f"User: {alert['username']} | "
            f"Severity: {alert['severity']} | "
            f"Flagged: {alert['flagged']}"
        )

        print(f"Message: {alert['message']}")
        print("-" * 100)


# ------------------------------------------------------------
# MAIN PROGRAM FUNCTION
# ------------------------------------------------------------

def main():
    """
    Run the secure database automation process.

    This function controls the order of the lab tasks and handles
    database, file, and unexpected errors.
    """

    # Set the connection variable to None before attempting
    # to connect to the database.
    connection = None

    # Display introductory information in the terminal.
    print("Starting secure database automation...")
    print("Student: Devon Brown")
    print(f"Database: {database_file}")
    print("-" * 60)

    # Record that the program has started.
    logging.info("Secure database automation started.")

    try:
        # ----------------------------------------------------
        # STEP 1: CONNECT TO SQLITE
        # ----------------------------------------------------

        # Connect to security.db.
        #
        # SQLite automatically creates the database file
        # if it does not already exist.
        connection = sqlite3.connect(database_file)

        # Configure rows so columns can be accessed by name.
        #
        # Example:
        # alert["username"]
        #
        # instead of:
        # alert[2]
        connection.row_factory = sqlite3.Row

        logging.info(
            "Connected successfully to the SQLite database."
        )

        # ----------------------------------------------------
        # STEP 2: CREATE THE LOGS TABLE
        # ----------------------------------------------------

        create_logs_table(connection)

        # ----------------------------------------------------
        # STEP 3: INSERT SAMPLE SECURITY EVENTS
        # ----------------------------------------------------

        insert_sample_logs(connection)

        # ----------------------------------------------------
        # STEP 4: FLAG ERROR EVENTS
        # ----------------------------------------------------

        flagged_count = flag_error_events(connection)

        # ----------------------------------------------------
        # STEP 5: SELECT WARNING AND ERROR EVENTS
        # ----------------------------------------------------

        # Store the severity values separately from the query.
        alert_levels = (
            "WARNING",
            "ERROR"
        )

        # Retrieve matching security events.
        alerts = retrieve_alerts(
            connection,
            alert_levels
        )

        # ----------------------------------------------------
        # STEP 6: EXPORT THE ALERTS TO CSV
        # ----------------------------------------------------

        export_alerts_to_csv(alerts)

        # ----------------------------------------------------
        # STEP 7: DISPLAY THE RESULTS
        # ----------------------------------------------------

        display_alerts(alerts)

        # Display a final summary in the terminal.
        print()
        print(f"ERROR events flagged: {flagged_count}")
        print(f"Alerts exported to: {csv_file}")
        print(f"Execution log saved to: {log_file}")
        print("Database automation completed successfully.")

        # Record successful completion in run.log.
        logging.info(
            "Secure database automation completed successfully."
        )

    # --------------------------------------------------------
    # DATABASE ERROR HANDLING
    # --------------------------------------------------------

    except sqlite3.Error as database_error:
        # Handle errors caused by SQLite operations.
        print(f"Database error: {database_error}")

        # logging.exception records both the error message
        # and the full Python traceback in run.log.
        logging.exception(
            "A SQLite database error occurred: %s",
            database_error
        )

    # --------------------------------------------------------
    # FILE ERROR HANDLING
    # --------------------------------------------------------

    except OSError as file_error:
        # Handle problems creating or writing the CSV or log file.
        print(f"File error: {file_error}")

        logging.exception(
            "A file operation error occurred: %s",
            file_error
        )

    # --------------------------------------------------------
    # UNEXPECTED ERROR HANDLING
    # --------------------------------------------------------

    except Exception as unexpected_error:
        # Catch any other error that was not handled above.
        print(f"Unexpected error: {unexpected_error}")

        logging.exception(
            "An unexpected error occurred: %s",
            unexpected_error
        )

    # --------------------------------------------------------
    # CLEANUP
    # --------------------------------------------------------

    finally:
        # Always close the database connection.
        #
        # This runs whether the program succeeds or fails.
        # Closing the connection releases database resources
        # and helps protect availability and data integrity.
        if connection is not None:
            connection.close()

            logging.info(
                "The SQLite database connection was closed."
            )


# ------------------------------------------------------------
# PROGRAM STARTING POINT
# ------------------------------------------------------------

# This condition ensures that main() runs only when this file
# is executed directly.
#
# It will not automatically run if the file is imported
# into another Python program.
if __name__ == "__main__":
    main()