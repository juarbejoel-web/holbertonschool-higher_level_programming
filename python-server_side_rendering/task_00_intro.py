#!/usr/bin/python3
"""Generate personalized invitation files from a template and attendees."""
import os

PLACEHOLDERS = ["name", "event_title", "event_date", "event_location"]


def generate_invitations(template, attendees):
    """Write one output_X.txt file per attendee using the template."""
    if not isinstance(template, str):
        print("Error: Invalid input type for template: expected str, got {}"
              .format(type(template).__name__))
        return
    if not isinstance(attendees, list) or \
            not all(isinstance(a, dict) for a in attendees):
        print("Error: Invalid input type for attendees: "
              "expected a list of dictionaries")
        return
    if not template.strip():
        print("Template is empty, no output files generated.")
        return
    if not attendees:
        print("No data provided, no output files generated.")
        return

    for index, attendee in enumerate(attendees, start=1):
        content = template
        for key in PLACEHOLDERS:
            value = attendee.get(key)
            if value is None or value == "":
                value = "N/A"
            content = content.replace("{" + key + "}", str(value))
        filename = "output_{}.txt".format(index)
        try:
            with open(filename, "w", encoding="utf-8") as f:
                f.write(content)
        except OSError as e:
            print("Error writing {}: {}".format(filename, e))
