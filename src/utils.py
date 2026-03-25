def is_office_hours(dt_obj):
    # Returns True if between 9 AM and 6 PM
    return 9 <= dt_obj.hour < 18