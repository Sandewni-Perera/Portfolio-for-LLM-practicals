
import os
import datetime

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build


# Google Calendar permissions
SCOPES = ["https://www.googleapis.com/auth/calendar"]


def connect_calendar():
    """Connect to Google Calendar using OAuth."""

    credentials = None

    if os.path.exists("token.json"):
        credentials = Credentials.from_authorized_user_file(
            "token.json", SCOPES
        )

    if not credentials or not credentials.valid:

        if credentials and credentials.expired and credentials.refresh_token:
            credentials.refresh(Request())

        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json", SCOPES
            )
            credentials = flow.run_local_server(
                host="localhost",
                port=0,
                open_browser=True,
                authorization_prompt_message="Please authorize Google Calendar in your browser.",
                success_message="Google Calendar connected successfully. You can close this window."
)

        with open("token.json", "w") as token_file:
            token_file.write(credentials.to_json())

    service = build("calendar", "v3", credentials=credentials)

    print("Google Calendar connected successfully!")

    return service


# Check today's schedule
def check_today_schedule(service):

    today = datetime.date.today()

    start_time = datetime.datetime.combine(
        today, datetime.time.min
    ).isoformat() + "Z"

    end_time = datetime.datetime.combine(
        today, datetime.time.max
    ).isoformat() + "Z"

    events = service.events().list(
        calendarId="primary",
        timeMin=start_time,
        timeMax=end_time,
        maxResults=20,
        singleEvents=True,
        orderBy="startTime"
    ).execute()

    items = events.get("items", [])

    if not items:
        return "No events scheduled for today."

    output = []

    for event in items:
        start = event["start"].get(
            "dateTime", event["start"].get("date")
        )

        output.append(
            f"{start} - {event.get('summary', 'Untitled event')}"
        )

    return "\n".join(output)


# Create a new calendar event


def create_calendar_event(service, title, start_time, end_time):
    try:
        start_dt = datetime.datetime.fromisoformat(start_time)
        end_dt = datetime.datetime.fromisoformat(end_time)

        if end_dt <= start_dt:
            return "Error: End time must be after start time."

        event = {
            "summary": title,
            "start": {
                "dateTime": start_dt.isoformat(),
                "timeZone": "Asia/Colombo"
            },
            "end": {
                "dateTime": end_dt.isoformat(),
                "timeZone": "Asia/Colombo"
            }
        }

        created_event = service.events().insert(
            calendarId="primary",
            body=event
        ).execute()

        print("Google API response:", created_event)

        if not created_event.get("id"):
            return "Event creation failed. No event ID returned."

        return (
            "Event created successfully! "
            + created_event.get("htmlLink", "")
        )

    except ValueError as error:
        return f"Invalid date or time: {error}"

    except Exception as error:
        return f"Event creation failed: {error}"

# Main program
if __name__ == "__main__":

    calendar_service = connect_calendar()

    print("\n1. Check today's schedule")
    print("2. Create a calendar event")

    choice = input("\nChoose an option (1 or 2): ")

    if choice == "1":

        print("\nToday's schedule:")
        print(check_today_schedule(calendar_service))

    elif choice == "2":

        title = input("Enter event title: ")
        start = input("Start time (YYYY-MM-DDTHH:MM:SS): ")
        end = input("End time (YYYY-MM-DDTHH:MM:SS): ")

        confirmation = input(
            f"Create '{title}' from {start} to {end}? (yes/no): "
        )

        if confirmation.lower() == "yes":
            print(
                create_calendar_event(
                    calendar_service, title, start, end
                )
            )
        else:
            print("Event creation cancelled.")

    else:
        print("Invalid option.")
